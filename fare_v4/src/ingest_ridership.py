"""
ingest_ridership.py — Robust ingestion and audit of the Satu Data Jakarta dataset
"Jumlah Penumpang Angkutan Umum yang Terlayani per Hari" (all yearly/monthly files).

Purpose (v4, Priority 1):
  * Re-read EVERY raw file without silently dropping rows.
  * Parse heterogeneous date formats and thousands separators explicitly.
  * Keep LRT Jakarta and LRT Jabodebek separate.
  * Produce fact_ridership_daily (date x mode) with provenance and quality flags,
    plus audit tables that explain every excluded or suspicious row.
  * Compare the reconstruction with the legacy 243-date set.

Usage:
  python ingest_ridership.py --raw-dir data/raw/ridership --out-dir out \
      [--legacy-dates out/legacy_dates.csv]

Raw files are never modified. Nothing is imputed. Zero is never written for a missing date.
"""
from __future__ import annotations

import argparse
import hashlib
import re
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import pandas as pd

# --------------------------------------------------------------------------
# 1. Column aliases (Indonesian portal vs TUMI mirror vs manual exports)
# --------------------------------------------------------------------------
COLUMN_ALIASES = {
    "date_raw": ["tanggal", "date", "tgl", "periode_tanggal"],
    "mode_raw": ["jenis_moda", "mode_type", "moda", "jenis_angkutan"],
    "count_raw": ["jumlah_penumpang_per_hari", "number_of_passengers_per_day",
                  "jumlah_penumpang", "penumpang"],
    "period_raw": ["periode_data", "data_period", "bulan", "periode"],
}

# --------------------------------------------------------------------------
# 2. Mode normalisation — LRT Jakarta and LRT Jabodebek are DIFFERENT systems
# --------------------------------------------------------------------------
MODE_PATTERNS = [
    (r"mikro\s*trans", "mikrotrans"),   # listed separately from 2026-01; merged into transjakarta below
    # order matters: the more specific pattern first
    (r"lrt\s*-?\s*jabodebek|jabodebek\s*lrt", "lrt_jabodebek"),
    (r"^lrt(\s*jakarta)?$|^lrt\s*jkt$", "lrt_jakarta"),
    (r"^mrt(\s*jakarta)?$", "mrt_jakarta"),
    (r"^trans\s*-?\s*jakarta$|^transjakarta$|^tije$|^tj$", "transjakarta"),
    (r"^krl", "krl"),
    (r"railink|kereta\s*bandara", "railink"),
    (r"bus\s*sekolah", "school_bus"),
    (r"bus\s*reguler|bus\s*regular", "regular_bus"),
    (r"ojek|ojol", "online_motorcycle_taxi"),
    (r"taksi|taxi|bajaj", "taxi_bajaj"),
    (r"sewa\s*khusus", "special_rental"),
    (r"kapal|boat|ferry", "boat"),
]
PRIMARY_MODES = ["transjakarta", "mrt_jakarta", "lrt_jakarta"]

ID_MONTHS = {
    "januari": 1, "jan": 1, "februari": 2, "feb": 2, "pebruari": 2, "maret": 3, "mar": 3,
    "april": 4, "apr": 4, "mei": 5, "may": 5, "juni": 6, "jun": 6, "juli": 7, "jul": 7,
    "agustus": 8, "agu": 8, "agt": 8, "aug": 8, "september": 9, "sep": 9, "sept": 9,
    "oktober": 10, "okt": 10, "oct": 10, "november": 11, "nov": 11, "nop": 11,
    "desember": 12, "des": 12, "dec": 12,
}


def normalise_mode(raw: str) -> str:
    s = re.sub(r"\s+", " ", str(raw)).strip().lower()
    for pat, label in MODE_PATTERNS:
        if re.search(pat, s):
            return label
    return "UNMAPPED:" + s


# --------------------------------------------------------------------------
# 3. Date parsing — explicit, per-pattern, with an audit trail
# --------------------------------------------------------------------------
def _try(fmt: str, s: str):
    try:
        return datetime.strptime(s, fmt)
    except ValueError:
        return None


def parse_date(raw) -> tuple[pd.Timestamp | None, str]:
    """Return (timestamp, pattern_label). Never guesses silently:
    ambiguous d/m vs m/d is labelled 'ambiguous_dm' and resolved later per file."""
    if raw is None or (isinstance(raw, float) and np.isnan(raw)):
        return None, "empty"
    if isinstance(raw, (pd.Timestamp, datetime)):
        return pd.Timestamp(raw).normalize(), "native_datetime"
    s = str(raw).strip()
    if s == "" or s.lower() in {"nan", "none", "-"}:
        return None, "empty"
    # Excel serial (e.g. 44927 = 2023-01-01)
    if re.fullmatch(r"\d{5}(\.0+)?", s):
        n = int(float(s))
        if 40000 < n < 50000:
            return pd.Timestamp("1899-12-30") + pd.Timedelta(days=n), "excel_serial"
    # ISO with time component
    s_iso = re.sub(r"[T ]\d{1,2}:\d{2}(:\d{2})?(\.\d+)?Z?$", "", s)
    for fmt, label in [("%Y-%m-%d", "iso_dash"), ("%Y/%m/%d", "iso_slash"), ("%Y.%m.%d", "iso_dot"), ("%Y %m %d", "iso_space")]:
        d = _try(fmt, s_iso)
        if d:
            return pd.Timestamp(d), label
    # Indonesian / English month names: "1 April 2023", "01-Apr-23", "1 Mei 2023"
    m = re.fullmatch(r"(\d{1,2})[\s\-/.]+([A-Za-z]+)[\s\-/.]+(\d{2,4})", s)
    if m:
        dd, mon, yy = m.groups()
        mo = ID_MONTHS.get(mon.lower())
        if mo:
            y = int(yy) + (2000 if len(yy) == 2 else 0)
            try:
                return pd.Timestamp(year=y, month=mo, day=int(dd)), "day_monthname_year"
            except ValueError:
                return None, "invalid_calendar_date"
    # Numeric d/m/y or m/d/y
    m = re.fullmatch(r"(\d{1,2})[\-/.](\d{1,2})[\-/.](\d{2,4})", s)
    if m:
        a, b, yy = (int(x) for x in m.groups())
        y = yy + (2000 if yy < 100 else 0)
        if a > 12 and b <= 12:
            return pd.Timestamp(year=y, month=b, day=a), "dmy"
        if b > 12 and a <= 12:
            return pd.Timestamp(year=y, month=a, day=b), "mdy"
        if a <= 12 and b <= 12:
            return None, "ambiguous_dm"  # resolved per file below
    return None, "unparsed"


def resolve_ambiguous(df: pd.DataFrame) -> pd.DataFrame:
    """For rows labelled 'ambiguous_dm', choose d/m/y or m/d/y per source file using the
    unambiguous rows of the same file. If the file has no unambiguous evidence, keep them
    unparsed (flagged) — never guess."""
    out = df.copy()
    for f, g in out.groupby("source_file"):
        amb = g["date_pattern"] == "ambiguous_dm"
        if not amb.any():
            continue
        votes = g.loc[g["date_pattern"].isin(["dmy", "mdy"]), "date_pattern"].value_counts()
        if len(votes) == 1:
            order = votes.index[0]
        elif len(votes) == 0:
            # fall back to Indonesian convention ONLY if the file is a monthly file whose
            # day component spans >12 values elsewhere — otherwise leave unresolved
            continue
        else:
            continue  # mixed evidence: leave unresolved
        for idx in g.index[amb]:
            a, b, yy = (int(x) for x in re.split(r"[\-/.]", str(out.at[idx, "date_raw"]).strip()))
            y = yy + (2000 if yy < 100 else 0)
            day, mon = (a, b) if order == "dmy" else (b, a)
            out.at[idx, "date"] = pd.Timestamp(year=y, month=mon, day=day)
            out.at[idx, "date_pattern"] = f"ambiguous_resolved_{order}"
    return out


# --------------------------------------------------------------------------
# 4. Passenger-count parsing — thousands separators made explicit
# --------------------------------------------------------------------------
def parse_count(raw) -> tuple[float | None, str]:
    if raw is None or (isinstance(raw, float) and np.isnan(raw)):
        return None, "empty"
    if isinstance(raw, (int, np.integer)):
        return float(raw), "integer"
    if isinstance(raw, (float, np.floating)):
        return (float(raw), "float_integral") if float(raw).is_integer() else (float(raw), "float_fractional_SUSPECT")
    s = str(raw).strip().replace(" ", "").replace(" ", "")
    if s in {"", "-", "nan"}:
        return None, "empty"
    if re.fullmatch(r"\d+", s):
        return float(s), "plain_digits"
    if re.fullmatch(r"\d{1,3}(,\d{3})+", s):
        return float(s.replace(",", "")), "comma_thousands"
    if re.fullmatch(r"\d{1,3}(\.\d{3})+", s):
        # Indonesian thousands separator. A naive to_numeric would read "814.881" as 814.881.
        return float(s.replace(".", "")), "dot_thousands"
    if re.fullmatch(r"\d+\.\d{1,2}", s) or re.fullmatch(r"\d+,\d{1,2}", s):
        return float(s.replace(",", ".")), "decimal_SUSPECT"
    return None, "unparsed"


# --------------------------------------------------------------------------
# 5. Load all raw files with provenance
# --------------------------------------------------------------------------
def _read_any(path: Path) -> pd.DataFrame:
    if path.suffix.lower() in {".xlsx", ".xls"}:
        return pd.read_excel(path, dtype=str)
    for enc in ("utf-8-sig", "latin-1"):
        for sep in (",", ";", "\t"):
            try:
                df = pd.read_csv(path, dtype=str, sep=sep, encoding=enc, keep_default_na=False)
                if df.shape[1] >= 3:
                    return df
            except Exception:
                continue
    raise ValueError(f"cannot read {path}")


def _standardise_columns(df: pd.DataFrame) -> pd.DataFrame:
    lower = {c: re.sub(r"\s+", "_", c.strip().lower()) for c in df.columns}
    df = df.rename(columns=lower)
    rename = {}
    for target, aliases in COLUMN_ALIASES.items():
        for a in aliases:
            if a in df.columns and target not in rename.values():
                rename[a] = target
                break
    df = df.rename(columns=rename)
    missing = [c for c in ("date_raw", "mode_raw", "count_raw") if c not in df.columns]
    if missing:
        raise KeyError(f"required columns not found: {missing}; got {list(df.columns)}")
    return df


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def load_raw(paths: list[Path]) -> tuple[pd.DataFrame, pd.DataFrame]:
    frames, manifest = [], []
    for p in sorted(paths):
        raw = _read_any(p)
        n_raw = len(raw)
        df = _standardise_columns(raw)
        df["source_file"] = p.name
        df["source_row"] = np.arange(2, len(df) + 2)  # 1-based + header
        frames.append(df)
        manifest.append({"source_file": p.name, "sha256": sha256(p), "rows_raw": n_raw,
                         "columns": "|".join(raw.columns),
                         "ingested_at_utc": datetime.now(timezone.utc).isoformat(timespec="seconds")})
    return pd.concat(frames, ignore_index=True), pd.DataFrame(manifest)


# --------------------------------------------------------------------------
# 6. Build fact table + audit
# --------------------------------------------------------------------------
def build(paths: list[Path], legacy_dates: set | None = None):
    raw, manifest = load_raw(paths)
    parsed = raw["date_raw"].map(parse_date)
    raw["date"] = [p[0] for p in parsed]
    raw["date_pattern"] = [p[1] for p in parsed]
    raw = resolve_ambiguous(raw)
    cnt = raw["count_raw"].map(parse_count)
    raw["passengers"] = [c[0] for c in cnt]
    raw["count_pattern"] = [c[1] for c in cnt]
    raw["mode"] = raw["mode_raw"].map(normalise_mode)

    # ---- row-level exclusion log (nothing disappears silently) ----
    raw["exclusion_reason"] = ""
    raw.loc[raw["date"].isna(), "exclusion_reason"] = "date:" + raw["date_pattern"].astype(str)
    raw.loc[raw["passengers"].isna() & (raw["exclusion_reason"] == ""), "exclusion_reason"] = \
        "count:" + raw["count_pattern"].astype(str)
    raw.loc[raw["mode"].str.startswith("UNMAPPED") & (raw["exclusion_reason"] == ""), "exclusion_reason"] = "mode:unmapped"

    ok = raw[raw["exclusion_reason"] == ""].copy()
    ok["date"] = pd.to_datetime(ok["date"])

    # ---- duplicates (same date x mode) ----
    dup_groups = ok.groupby(["date", "mode"])["passengers"].agg(["count", "nunique", "min", "max"])
    conflicts = dup_groups[(dup_groups["count"] > 1)].reset_index()
    conflicts["conflict_type"] = np.where(conflicts["nunique"] > 1, "conflicting_values", "exact_duplicate")

    # Exact duplicates are kept once. Conflicting values (same date x mode, different counts)
    # are NOT resolved automatically: all their rows go to conflict_rows and the key is
    # withheld from fact_ridership_daily (treated as missing for outlier screening and
    # forecasting) until a documented manual resolution is supplied.
    ok = ok.sort_values(["date", "mode", "source_file", "source_row"])
    conflicting_keys = set(map(tuple, conflicts.loc[conflicts["conflict_type"] == "conflicting_values",
                                                    ["date", "mode"]].values))
    is_conflict = pd.Series([(d, m) in conflicting_keys for d, m in zip(ok["date"], ok["mode"])], index=ok.index)
    conflict_rows = ok[is_conflict][["date", "mode", "passengers", "source_file", "source_row",
                                     "date_raw", "count_raw", "mode_raw"]].assign(status="CONFLICT_UNRESOLVED")
    ok = ok[~is_conflict].copy()
    ok["quality_flag"] = ""
    ok.loc[ok["count_pattern"].str.contains("SUSPECT"), "quality_flag"] = "COUNT_FORMAT_SUSPECT"
    fact = ok.drop_duplicates(["date", "mode", "passengers"], keep="first")
    assert not fact.duplicated(["date", "mode"]).any(), "fact must be unique on date x mode"

    fact = fact[["date", "mode", "passengers", "source_file", "source_row", "date_raw", "date_pattern",
                 "count_raw", "count_pattern", "mode_raw", "quality_flag"]].reset_index(drop=True)

    # From 2026-01 Satu Data reports Mikrotrans separately; BPS TransJakarta = TRANSJAKARTA + MIKROTRANS
    # (Sep 2026: 22,667,587 + 17,012,508 = 39,680,095). Merge so the series has no level break.
    mk = fact[fact["mode"] == "mikrotrans"].set_index("date")["passengers"]
    if len(mk):
        is_tj = (fact["mode"] == "transjakarta") & fact["date"].isin(mk.index)
        fact.loc[is_tj, "passengers"] = fact.loc[is_tj, "passengers"].to_numpy() + fact.loc[is_tj, "date"].map(mk).to_numpy()
        fact.loc[is_tj, "quality_flag"] = "TJ_INCLUDES_MIKROTRANS"
        fact = fact[fact["mode"] != "mikrotrans"].reset_index(drop=True)

    # ---- outlier screening (flag only; classification needs manual trace) ----
    fact = flag_outliers(fact)

    # ---- coverage audit (conflict-withheld days counted separately) ----
    cov = coverage_audit(fact)
    nconf = conflict_rows.groupby("mode")["date"].nunique()
    cov["conflict_withheld_days"] = cov["mode"].map(nconf).fillna(0).astype(int)
    pattern_audit = (raw.groupby(["source_file", "date_pattern", "count_pattern"]).size()
                     .rename("rows").reset_index())
    month_audit = (fact.assign(month=fact["date"].dt.to_period("M").astype(str))
                   .groupby(["mode", "month"]).agg(days=("date", "nunique"), total=("passengers", "sum"))
                   .reset_index())
    excluded = raw[raw["exclusion_reason"] != ""][["source_file", "source_row", "date_raw", "mode_raw",
                                                     "count_raw", "exclusion_reason"]]
    legacy_cmp = None
    if legacy_dates is not None:
        recon = set(fact.loc[fact["mode"].isin(PRIMARY_MODES), "date"].dt.strftime("%Y-%m-%d"))
        legacy_cmp = pd.DataFrame({
            "metric": ["legacy_dates", "reconstructed_dates_primary", "in_both", "only_reconstructed", "only_legacy"],
            "value": [len(legacy_dates), len(recon), len(recon & legacy_dates),
                      len(recon - legacy_dates), len(legacy_dates - recon)]})
        # which raw date patterns explain dates the legacy parser (format='%Y-%m-%d') dropped
        legacy_rule = raw["date_raw"].astype(str).str.strip().str.fullmatch(r"\d{4}-\d{2}-\d{2}")
        dropped_by_legacy = raw[~legacy_rule & raw["mode"].isin(PRIMARY_MODES)]
        legacy_cmp = pd.concat([legacy_cmp, pd.DataFrame({
            "metric": ["rows_legacy_parser_would_drop_primary_modes"],
            "value": [len(dropped_by_legacy)]})], ignore_index=True)
    return fact, {"manifest": manifest, "coverage": cov, "patterns": pattern_audit,
                  "months": month_audit, "excluded_rows": excluded, "duplicates": conflicts,
                  "conflict_rows": conflict_rows, "legacy_comparison": legacy_cmp}


def coverage_audit(fact: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for mode, g in fact.groupby("mode"):
        dates = pd.DatetimeIndex(sorted(g["date"].unique()))
        full = pd.date_range(dates.min(), dates.max(), freq="D")
        missing = full.difference(dates)
        # contiguous gap runs
        runs, start, prev = [], None, None
        for d in missing:
            if start is None:
                start = prev = d
            elif d - prev == pd.Timedelta(days=1):
                prev = d
            else:
                runs.append((start, prev)); start = prev = d
        if start is not None:
            runs.append((start, prev))
        rows.append({"mode": mode, "first_date": dates.min().date(), "last_date": dates.max().date(),
                     "observed_days": len(dates), "span_days": len(full), "missing_days": len(missing),
                     "gap_runs": "; ".join(f"{a.date()}..{b.date()}({(b - a).days + 1}d)" for a, b in runs)})
    return pd.DataFrame(rows)


def flag_outliers(fact: pd.DataFrame, threshold: float = np.log(2)) -> pd.DataFrame:
    """Robust ratio to the median of the previous 4 same-weekday observations.
    Flags only; classification (data error vs genuine event) is manual (trace to raw)."""
    out = fact.copy()
    out["outlier_flag"] = False
    out["log_ratio_to_sameday_median"] = np.nan
    for mode, g in out.groupby("mode"):
        g = g.sort_values("date")
        s = g.set_index("date")["passengers"]
        med = pd.Series(index=s.index, dtype=float)
        for d in s.index:
            prev = [d - pd.Timedelta(weeks=k) for k in range(1, 5)]
            vals = s.reindex(prev).dropna()
            med[d] = vals.median() if len(vals) >= 2 else np.nan
        lr = np.log(s.where(s > 0) / med)
        out.loc[g.index, "log_ratio_to_sameday_median"] = lr.values
        out.loc[g.index, "outlier_flag"] = (lr.abs() > threshold).fillna(False).values
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw-dir", required=True)
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--legacy-dates", default=None, help="CSV with a 'date' column (legacy 243-date set)")
    a = ap.parse_args()
    paths = [p for p in Path(a.raw_dir).iterdir() if p.suffix.lower() in {".csv", ".xlsx", ".xls"}]
    legacy = None
    if a.legacy_dates:
        legacy = set(pd.read_csv(a.legacy_dates)["date"].astype(str))
    fact, audit = build(paths, legacy)
    out = Path(a.out_dir); out.mkdir(parents=True, exist_ok=True)
    fact.to_csv(out / "fact_ridership_daily.csv", index=False)
    for k, v in audit.items():
        if v is not None:
            v.to_csv(out / f"audit_ridership_{k}.csv", index=False)
    print(audit["coverage"].to_string(index=False))
    if audit["legacy_comparison"] is not None:
        print(audit["legacy_comparison"].to_string(index=False))


if __name__ == "__main__":
    main()
