"""
report_results.py — turns empirical outputs into paper-ready tables (CSV + LaTeX booktabs).

Tables (written to <out>/tables/):
  T_forecast_accuracy   mean MAE and MASE per mode x model, development vs evaluation targets
  T_forecaster_choice   frozen forecaster per mode with its development MASE
  T_decision            selected rule (calibration) vs oracle rule (evaluation), regret, Q1–Q3
  T_burden              captive-commuter burden B_g = N * mean weekday fare / Y_g, per group,
                        for A0 and the selected rule, non-eligible and eligible fares
  T_legacy_comparison   date coverage and fares: legacy 243-date model vs v4
Every LaTeX table carries a comment line with the data status passed in (EMPIRICAL / SYNTHETIC).
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd

MODE_NAMES = {"transjakarta": "TransJakarta", "mrt_jakarta": "MRT Jakarta", "lrt_jakarta": "LRT Jakarta"}


def _latex(df: pd.DataFrame, path: Path, caption: str, label: str, status: str, floatfmt="%.3f"):
    body = df.to_latex(index=False, escape=True, float_format=lambda x: floatfmt % x, na_rep="--")
    body = body.replace("\\toprule", "\\hline").replace("\\midrule", "\\hline").replace("\\bottomrule", "\\hline")
    tex = (f"% data status: {status}\n\\begin{{table}}[!t]\n\\centering\n\\caption{{{caption}}}\n\\label{{{label}}}\n"
           f"\\footnotesize\n{body}\\end{{table}}\n")
    path.write_text(tex)


def forecast_accuracy(pred: pd.DataFrame, models, dev_end: str, eval_period) -> pd.DataFrame:
    p = pred.copy(); p["target_date"] = pd.to_datetime(p["target_date"])
    p = p[np.isfinite(p["y_true"])]
    p["period"] = np.where(p["target_date"] <= pd.Timestamp(dev_end), "development",
                           np.where(p["target_date"].between(*map(pd.Timestamp, eval_period)), "evaluation", "other"))
    rows = []
    for (m, per), g in p[p["period"] != "other"].groupby(["mode", "period"]):
        for mdl in models:
            gg = g[g[mdl].notna()]
            if gg.empty:
                continue
            err = (gg["y_true"] - gg[mdl]).abs()
            rows.append({"Mode": MODE_NAMES.get(m, m), "Period": per, "Model": mdl,
                         "MAE": err.mean(), "MASE": (err / gg["mase_scale"]).mean(), "n": len(gg)})
    return pd.DataFrame(rows)


def burden_table(detail: pd.DataFrame, summary: pd.DataFrame, Y: dict, N: float) -> pd.DataFrame:
    """Uses evaluation-period, forecast-driven fares (what passengers would actually pay)."""
    rows = []
    ev = detail[detail["period"] == "evaluation_forecast"]
    for _, s in summary.iterrows():
        sub = ev[(ev["mode"] == s["mode"]) & (ev["regime"] == s["regime"]) & (ev["baseline"] == s["baseline"])]
        for rule in sorted({"A0", s["selected_rule_calibration"]}):
            r = sub[sub["rule"] == rule]
            if r.empty:
                continue
            r = r.iloc[0]
            for g, y in Y.items():
                rows.append({"Mode": MODE_NAMES.get(s["mode"], s["mode"]), "Regime": s["regime"],
                             "Baseline": s["baseline"], "Rule": rule, "Group": g,
                             "Burden non-eligible (%)": 100 * N * r["mean_fare_noneligible_weekday"] / y,
                             "Burden eligible (%)": 100 * N * r["mean_fare_eligible_weekday"] / y})
    return pd.DataFrame(rows)


def legacy_comparison(fact: pd.DataFrame, legacy_dates: pd.Series | None, legacy_fares: pd.DataFrame | None,
                      summary: pd.DataFrame) -> pd.DataFrame:
    rows = []
    fact = fact.copy(); fact["date"] = pd.to_datetime(fact["date"])
    for m, g in fact[fact["mode"].isin(MODE_NAMES)].groupby("mode"):
        row = {"Mode": MODE_NAMES[m], "v4 days": g["date"].nunique(),
               "v4 first": str(g["date"].min().date()), "v4 last": str(g["date"].max().date())}
        if legacy_dates is not None:
            ld = set(pd.to_datetime(legacy_dates).dt.normalize())
            row["Legacy days"] = len(ld)
            row["Legacy days in 2023 recovered"] = len(ld & set(g["date"]))
            row["New 2023 days"] = len(set(g.loc[g["date"].dt.year == 2023, "date"]) - ld)
        cur = summary[(summary["mode"] == m) & (summary["regime"] == "current")]
        row["v4 current-law rule"] = cur["selected_rule_calibration"].iloc[0] if len(cur) else None
        rows.append(row)
    out = pd.DataFrame(rows)
    if legacy_fares is not None and len(legacy_fares):
        out = out.merge(legacy_fares, on="Mode", how="left")
    return out


def write_all(out_dir: Path, pred, metrics_models, selection: dict, summary, detail, fact, Y: dict, N: float,
              dev_end: str, eval_period, status: str, legacy_dates=None, legacy_fares=None):
    t = out_dir / "tables"; t.mkdir(parents=True, exist_ok=True)
    fa = forecast_accuracy(pred, metrics_models, dev_end, eval_period)
    fa.to_csv(t / "T_forecast_accuracy.csv", index=False)
    fa_wide = fa.pivot_table(index=["Mode", "Model"], columns="Period", values="MASE").reset_index()
    _latex(fa_wide, t / "T_forecast_accuracy.tex", "Mean absolute scaled error by mode and forecaster",
           "tab:forecast", status)
    ch = pd.DataFrame([{"Mode": MODE_NAMES.get(m, m), "Selected forecaster": s,
                        "Development MASE": selection["dev_MASE"][m][s]}
                       for m, s in selection["selected_per_mode"].items()])
    ch.to_csv(t / "T_forecaster_choice.csv", index=False)
    _latex(ch, t / "T_forecaster_choice.tex", "Forecaster frozen at the end of the development period",
           "tab:choice", status)
    dec = summary[["mode", "regime", "baseline", "status", "selected_rule_calibration", "oracle_rule_evaluation",
                   "regret_evaluation", "evaluation_Q1", "evaluation_Q2", "evaluation_Q3"]].copy()
    dec["mode"] = dec["mode"].map(MODE_NAMES).fillna(dec["mode"])
    dec.columns = ["Mode", "Regime", "Baseline", "Status", "Selected", "Oracle", "Regret", "Q1", "Q2", "Q3"]
    dec[["Regret", "Q1", "Q2", "Q3"]] = dec[["Regret", "Q1", "Q2", "Q3"]].round(6) + 0.0  # drop float noise and -0.0
    dec.to_csv(t / "T_decision.csv", index=False)
    _latex(dec.drop(columns=["Status"]), t / "T_decision.tex",
           "Selected fare-policy rule (development) and oracle rule (evaluation)", "tab:decision", status)
    bt = burden_table(detail, summary, Y, N)
    bt.to_csv(t / "T_burden.csv", index=False)
    _latex(bt[bt["Baseline"] == "overall"].drop(columns=["Baseline"]), t / "T_burden.tex",
           f"Weekday fare burden of a captive commuter ({int(N)} trips per month), percent of per-capita expenditure",
           "tab:burden", status, floatfmt="%.1f")
    lc = legacy_comparison(fact, legacy_dates, legacy_fares, summary)
    lc.to_csv(t / "T_legacy_comparison.csv", index=False)
    _latex(lc, t / "T_legacy_comparison.tex", "Legacy prototype versus v4 framework", "tab:legacy", status,
           floatfmt="%.0f")
    (t / "README.txt").write_text(f"data status: {status}\nY groups (Rp/person/month): {json.dumps(Y)}\nN = {N}\n")
    return t
