"""
forecast_backtest.py — rolling-origin, direct multi-horizon backtest (v4.1 protocol).

Models (unchanged set; one per approach):
  naive      last observed value at origin
  snaive     most recent same-weekday value available at origin (m = 7)
  mean4      mean of the last 4 same-weekday values available at origin
  ridge      Ridge on log(y), per mode
  rf_local   RandomForestRegressor per mode
  rf_pooled  one RandomForest across modes on y / b_{i,t} with mode indicator
  gbr_local  HistGradientBoostingRegressor per mode

Timing with data latency L (days):
  decision day d = the day the weekly fare schedule is fixed; data known up to origin t = d - L;
  target days d+1..d+7  ->  horizons h = L+1 .. L+7 relative to t.
  Primary assumption L = 1 (a day's count is available the next day); sensitivity L in {0, 3}.

Rules enforced:
  * every training target <= t; baselines/scales from dates <= t
  * lags via date index; lag in a gap -> NaN -> row dropped (never imputed); lags l >= h only
  * calendar features describe the TARGET day; feature set chosen by --feature-set
  * all forecasts floored at 0 BEFORE metrics, intervals and any fare calculation
  * intervals: forward-chaining pool of log errors from EARLIER origins only;
    reported as calibrated only after MIN_CALIB residuals for that mode x h (default 26 ~ half a year)
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingRegressor, RandomForestRegressor
from sklearn.linear_model import Ridge

MODELS = ["naive", "snaive", "mean4", "ridge", "rf_local", "rf_pooled", "gbr_local"]
BASE_CAL = ["is_national_holiday", "is_cuti_bersama", "is_bridge_day", "is_idulfitri_window"]
# feature sets: generic names; per-mode columns are mapped in design()
FEATURE_SETS = {
    "primary":          BASE_CAL + ["promo", "pergub33"],          # promo = CONFIRMED events only
    "no_policy_break":  BASE_CAL + ["promo"],
    "promo_headline":   BASE_CAL + ["promo_headline", "pergub33"],  # sensitivity incl. HEADLINE_ONLY
    "plus_ramadan":     BASE_CAL + ["promo", "pergub33", "is_ramadan"],         # only after dates verified
    "plus_school":      BASE_CAL + ["promo", "pergub33", "is_school_holiday"],  # only after official SKs
}
LAG_CANDIDATES = [7, 14, 21, 28, 35]
MIN_CALIB = 26


def _cal_column(generic: str, mode: str) -> str:
    return {"promo": f"promo_{mode}", "promo_headline": f"promo_{mode}_headline",
            "pergub33": f"pergub33_{mode}"}.get(generic, generic)


def design(series: pd.Series, cal: pd.DataFrame, h: int, mode: str, feats: list[str]) -> pd.DataFrame:
    idx = pd.date_range(series.index.min(), series.index.max(), freq="D")
    y = series.reindex(idx)
    d = pd.DataFrame({"origin": idx, "target_date": idx + pd.Timedelta(days=h)})
    d["y_target"] = y.reindex(d["target_date"]).values
    d["y_last"] = y.values
    d["mean7"] = y.rolling(7, min_periods=7).mean().values
    for l in [l for l in LAG_CANDIDATES if l >= h][:4]:
        d[f"lag{l}"] = y.reindex(d["target_date"] - pd.Timedelta(days=l)).values
    c = cal.set_index("date").reindex(d["target_date"])
    for k in range(7):
        d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
    for g in feats:
        col = _cal_column(g, mode)
        if col not in c.columns:
            raise KeyError(f"calendar column {col} missing")
        d[g] = c[col].astype("boolean").fillna(False).astype(int).values
    return d


def _fc(d):
    return [c for c in d.columns if c not in ("origin", "target_date", "y_target")]


def _same_weekday_values(s: pd.Series, tgt, t, k_max=8):
    out = []
    for k in range(1, k_max + 1):
        dd = tgt - pd.Timedelta(days=7 * k)
        if dd <= t and dd in s.index:
            out.append(s[dd])
    return out


def run(fact, cal, modes, first_origin, last_origin, latency=1, feature_set="primary",
        step_days=7, seed=0, n_trees=300):
    cal = cal.copy(); cal["date"] = pd.to_datetime(cal["date"])
    feats = FEATURE_SETS[feature_set]
    H = list(range(latency + 1, latency + 8))
    series = {m: fact[fact["mode"] == m].set_index("date")["passengers"].sort_index() for m in modes}
    designs = {(m, h): design(series[m], cal, h, m, feats) for m in modes for h in H}
    preds = []
    for t in pd.date_range(first_origin, last_origin, freq=f"{step_days}D"):
        for h in H:
            pool_tr, pool_te = [], []
            for m in modes:
                s = series[m]; hist = s[s.index <= t]
                if len(hist) < 60 or t not in s.index:
                    continue
                b = hist.mean(); d = designs[(m, h)]; fc = _fc(d)
                tr = d[d["target_date"] <= t].dropna(subset=fc + ["y_target"])
                te = d[d["origin"] == t].dropna(subset=fc)
                if te.empty or len(tr) < 30:
                    continue
                tgt = te["target_date"].iloc[0]
                row = {"mode": m, "origin": t, "decision_day": t + pd.Timedelta(days=latency), "h": h,
                       "target_date": tgt, "y_true": s.get(tgt, np.nan), "feature_set": feature_set,
                       "latency": latency}
                row["naive"] = hist.iloc[-1]
                sw = _same_weekday_values(s, tgt, t)
                row["snaive"] = sw[0] if sw else np.nan
                row["mean4"] = float(np.mean(sw[:4])) if len(sw) >= 1 else np.nan
                scale = np.array([b if c.startswith(("lag", "y_", "mean")) else 1.0 for c in fc])
                Xtr, Xte = tr[fc].values.astype(float), te[fc].values.astype(float)
                ridge = Ridge(alpha=1.0).fit(Xtr / scale, np.log(tr["y_target"].clip(lower=1).values))
                row["ridge"] = float(np.exp(ridge.predict(Xte / scale)[0]))
                rf = RandomForestRegressor(n_estimators=n_trees, min_samples_leaf=3, random_state=seed, n_jobs=-1)
                row["rf_local"] = float(rf.fit(Xtr, tr["y_target"].values).predict(Xte)[0])
                gb = HistGradientBoostingRegressor(max_iter=min(200, n_trees), learning_rate=0.05, random_state=seed)
                row["gbr_local"] = float(gb.fit(Xtr, tr["y_target"].values).predict(Xte)[0])
                hs = hist.asfreq("D")
                row["mase_scale"] = float((hs - hs.shift(7)).abs().mean())
                preds.append(row)
                sc = [c for c in fc if c.startswith(("lag", "y_", "mean"))]
                trp, tep = tr.copy(), te.copy()
                trp[sc] = trp[sc] / b; tep[sc] = tep[sc] / b; trp["y_target"] = trp["y_target"] / b
                for mm in modes:
                    trp[f"mode_{mm}"] = int(mm == m); tep[f"mode_{mm}"] = int(mm == m)
                pool_tr.append(trp); pool_te.append((len(preds) - 1, tep, b))
            if pool_tr:
                P = pd.concat(pool_tr); fcp = _fc(P)
                rfp = RandomForestRegressor(n_estimators=n_trees, min_samples_leaf=3, random_state=seed, n_jobs=-1)
                rfp.fit(P[fcp].values.astype(float), P["y_target"].values)
                for k, tep, b in pool_te:
                    preds[k]["rf_pooled"] = float(rfp.predict(tep[fcp].values.astype(float))[0] * b)
    P = pd.DataFrame(preds)
    # zero floor BEFORE anything downstream; keep a count of floored forecasts
    for mdl in MODELS:
        P[f"{mdl}_floored"] = P[mdl] < 0
        P[mdl] = P[mdl].clip(lower=0)
    P = add_intervals(P)
    return P, metrics(P)


def add_intervals(P, lo=0.05, hi=0.95, min_calib=MIN_CALIB):
    P = P.sort_values(["mode", "h", "origin"]).copy()
    for mdl in MODELS:
        P[f"{mdl}_lo"] = np.nan; P[f"{mdl}_hi"] = np.nan; P[f"{mdl}_n_calib"] = 0
        for _, g in P.groupby(["mode", "h"]):
            for i in g.index:
                t = P.at[i, "origin"]
                past = g[(g["target_date"] <= t) & np.isfinite(g["y_true"]) & (g[mdl] > 0) & (g["y_true"] > 0)]
                P.at[i, f"{mdl}_n_calib"] = len(past)
                if len(past) < min_calib:
                    continue
                e = np.log(past["y_true"] / past[mdl])
                P.at[i, f"{mdl}_lo"] = P.at[i, mdl] * np.exp(e.quantile(lo))
                P.at[i, f"{mdl}_hi"] = P.at[i, mdl] * np.exp(e.quantile(hi))
    return P


def metrics(P):
    rows = []
    for (m, h), g in P.groupby(["mode", "h"]):
        g = g[np.isfinite(g["y_true"])]
        for mdl in MODELS:
            gg = g[np.isfinite(g[mdl])]
            if gg.empty:
                continue
            err = gg["y_true"] - gg[mdl]
            cal = gg[[f"{mdl}_lo", f"{mdl}_hi"]].notna().all(axis=1)
            inside = ((gg["y_true"] >= gg[f"{mdl}_lo"]) & (gg["y_true"] <= gg[f"{mdl}_hi"]))[cal]
            rows.append({"mode": m, "h": h, "model": mdl, "n_origins": len(gg),
                         "MAE": err.abs().mean(), "RMSE": float(np.sqrt((err ** 2).mean())),
                         "MASE": (err.abs() / gg["mase_scale"]).mean(),
                         "n_interval_calibrated": int(cal.sum()),
                         "coverage_90_calibrated_only": inside.mean() if len(inside) else np.nan,
                         "n_floored": int(gg[f"{mdl}_floored"].sum())})
    return pd.DataFrame(rows)


def select_model(P: pd.DataFrame, dev_end: str, candidates=MODELS) -> dict:
    """Freeze the forecaster using ONLY targets <= dev_end (development period).
    Per mode: the candidate with the lowest mean scaled error over all development horizons/origins.
    Returns the choice plus the scores, so the selection is auditable."""
    D = P[(pd.to_datetime(P["target_date"]) <= pd.Timestamp(dev_end)) & np.isfinite(P["y_true"])]
    if D.empty:
        raise ValueError("no development-period forecasts: check origins vs dev_end")
    scores = {m: {mdl: float(((g["y_true"] - g[mdl]).abs() / g["mase_scale"]).mean())
                  for mdl in candidates if g[mdl].notna().any()}
              for m, g in D.groupby("mode")}
    sel = {m: min(sc, key=sc.get) for m, sc in scores.items()}
    return {"dev_end": dev_end, "selected_per_mode": sel, "dev_MASE": scores,
            "n_dev_rows": int(len(D)), "last_dev_target": str(pd.to_datetime(D["target_date"]).max().date())}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--fact", required=True)
    ap.add_argument("--calendar", required=True)
    ap.add_argument("--first-origin", required=True)
    ap.add_argument("--last-origin", required=True)
    ap.add_argument("--out-dir", required=True, help="use out/empirical/... for raw-data runs")
    ap.add_argument("--latency", type=int, default=1)
    ap.add_argument("--feature-set", default="primary", choices=list(FEATURE_SETS))
    ap.add_argument("--modes", default="transjakarta,mrt_jakarta,lrt_jakarta")
    ap.add_argument("--n-trees", type=int, default=300)
    a = ap.parse_args()
    fact = pd.read_csv(a.fact, parse_dates=["date"])
    if "outlier_class" in fact:  # manual classification: data errors are removed as targets and lags
        fact = fact[fact["outlier_class"].fillna("") != "data_error"]
    cal = pd.read_csv(a.calendar)
    P, M = run(fact, cal, a.modes.split(","), a.first_origin, a.last_origin, latency=a.latency,
               feature_set=a.feature_set, n_trees=a.n_trees)
    out = Path(a.out_dir) / f"L{a.latency}_{a.feature_set}"; out.mkdir(parents=True, exist_ok=True)
    P.to_csv(out / "backtest_predictions.csv", index=False)
    M.to_csv(out / "backtest_metrics.csv", index=False)
    print(M.groupby("model")[["MAE", "MASE", "coverage_90_calibrated_only"]].mean().sort_values("MASE").to_string())


if __name__ == "__main__":
    main()
