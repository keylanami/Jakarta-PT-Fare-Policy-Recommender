"""
decision_pipeline.py — forecast -> fare rules A0–A5 -> regime -> screen -> Q1–Q3 -> AHP–SAW,
with OUT-OF-SAMPLE rule selection (v4.1).

Legal regimes
  current : every fare product is fixed by regulation. TJ 3,500; LRT Jakarta 5,000; MRT each OD pair
            fixed by the Pergub 34/2019 matrix (L_od = U_od = F_od). Concessions also need a new
            regulation. => only A0 is admissible; reported as "no admissible alternative".
  reform_b: hypothetical band [(1-b)F, (1+b)F] per product (per OD for MRT). Concession rules allowed.
            Results are simulations of a hypothetical regulation, never legal fares.

Out-of-sample protocol
  calibration period : rule chosen from criteria computed on FORECAST-driven fares (as a planner would)
  evaluation period  : chosen rule applied with weekly forecasts; outcomes measured on REALISED demand;
                       oracle comparison = rule that would have been chosen with realised demand in the
                       evaluation period; regret reported. Weekly schedules still update weekly.

Inputs
  predictions CSV from forecast_backtest.py (columns: mode, origin, target_date, y_true, <model>)
  fact_ridership_daily.csv (for baselines b_{i,t} computed on dates <= origin)
  ref_mrt_od_fare_matrix.csv; optional ahp_judgments.csv (expert,i,j,value with i,j in Q1,Q2,Q3)
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

RULES = ["A0", "A1", "A2", "A3", "A4", "A5"]
CRIT = ["Q1", "Q2", "Q3"]
BENEFIT = {"Q1": True, "Q2": False, "Q3": False}
FLAT = {"transjakarta": 3500.0, "lrt_jakarta": 5000.0}
RI = {1: 0.0, 2: 0.0, 3: 0.58, 4: 0.90, 5: 1.12, 6: 1.24}


# ----------------------------------------------------------------------------------------------
# fare products
# ----------------------------------------------------------------------------------------------
def products(mode: str, od: pd.DataFrame | None, od_weighting: str) -> tuple[np.ndarray, np.ndarray]:
    """Return (status-quo fares per product, weights). Flat modes have one product."""
    if mode in FLAT:
        return np.array([FLAT[mode]]), np.array([1.0])
    f = od["fare_rp"].to_numpy(float)
    k = od["stations_apart"].to_numpy(float)
    w = {"uniform": np.ones_like(k), "short": 1.0 / k, "long": k}[od_weighting]   # [SCENARIO]
    return f, w / w.sum()


def G(rule: str, x: np.ndarray, alpha: float, c_up: float, c_dn: float, eligible: bool) -> np.ndarray:
    if rule == "A0":
        return np.zeros_like(x)
    if rule == "A2":
        return np.clip(alpha * x, -c_dn, c_up)
    if rule == "A4" or (rule == "A3" and eligible):
        return alpha * np.minimum(x, 0)
    return alpha * x  # A1, A3 non-eligible, A5 (cap applied afterwards)


def fares(rule, Dhat, F0, regime_beta, alpha, c_up, c_dn, F_cap):
    """Dhat: (T,), F0: (P,). Returns non-eligible and eligible passenger fares (T,P) and concession."""
    x = (Dhat - 1.0)[:, None]
    out = {}
    for e in (False, True):
        raw = F0[None, :] * (1 + G(rule, x, alpha, c_up, c_dn, e))
        if regime_beta is None:          # current law: fixed matrix / flat fare
            pol = np.broadcast_to(F0[None, :], raw.shape).copy()
        else:
            pol = np.clip(raw, (1 - regime_beta) * F0[None, :], (1 + regime_beta) * F0[None, :])
        out[e] = pol
    FN, FE = out[False], out[True]
    if rule == "A5" and regime_beta is not None:
        FE = np.minimum(FN, F_cap)
    S = np.maximum(0.0, FN - FE)
    assert (S >= 0).all()
    return FN, FE, S


# ----------------------------------------------------------------------------------------------
# criteria, screen, normalisation
# ----------------------------------------------------------------------------------------------
def criteria(FN, FE, F0, w, y, weekday, pi):
    rep = lambda F: F @ w                                    # representative fare per day (T,)
    fN, fE, f0 = rep(FN), rep(FE), float(F0 @ w)
    paid = (1 - pi) * fN + pi * fE
    Q1 = float(np.sum(y * (paid - f0)) / np.sum(y * f0))
    Q2 = float((fN[weekday].mean() - f0) / f0) if weekday.any() else 0.0
    Q3 = float(np.mean(np.abs(np.diff(fN))) / f0) if len(fN) > 1 else 0.0
    mN, mE = fN[weekday].mean(), fE[weekday].mean()
    if mN <= f0 + 1e-9:
        theta = 0.0
    elif mE >= f0 - 1e-9:
        theta = np.inf
    else:
        theta = (mN - f0) / (mN - mE)
    tier1 = mN <= f0 + 1e-9
    I1 = float(np.sum((fN / f0 - 1) * (y / y.mean() - 1)) / max(np.sum((y / y.mean() - 1) ** 2), 1e-12))
    return {"Q1": Q1, "Q2": Q2, "Q3": Q3, "theta_star": theta, "tier1_pass": tier1,
            "I1_responsiveness": I1, "mean_fare_noneligible_weekday": mN, "mean_fare_eligible_weekday": mE}


def anchored_bounds(beta, pi, F0, w, F_cap):
    f0 = float(F0 @ w)
    lowE = float(np.minimum((1 - beta) * F0, F_cap) @ w)
    q1_min = ((1 - pi) * (1 - beta) * f0 + pi * lowE - f0) / f0
    q1_max = beta
    return {"Q1": (q1_min, q1_max), "Q2": (-beta, beta), "Q3": (0.0, 2 * beta)}


def normalise(X: pd.DataFrame, bounds=None) -> pd.DataFrame:
    R = pd.DataFrame(index=X.index)
    for k in CRIT:
        lo, hi = bounds[k] if bounds else (X[k].min(), X[k].max())
        if hi - lo < 1e-12:
            R[k] = np.nan                                    # non-discriminating -> dropped
            continue
        R[k] = (X[k] - lo) / (hi - lo) if BENEFIT[k] else (hi - X[k]) / (hi - lo)
    return R


def saw(R: pd.DataFrame, w: dict) -> pd.Series:
    cols = [k for k in CRIT if R[k].notna().all()]
    ww = np.array([w[k] for k in cols]); ww = ww / ww.sum()
    return (R[cols] * ww).sum(axis=1)


# ----------------------------------------------------------------------------------------------
# weights
# ----------------------------------------------------------------------------------------------
def ahp_weights(judgments: pd.DataFrame | None):
    if judgments is None or judgments.empty:
        return {k: 1 / 3 for k in CRIT}, {"status": "PLACEHOLDER_EQUAL (no panel yet)", "CR": np.nan}
    n = len(CRIT); idx = {k: i for i, k in enumerate(CRIT)}
    mats = []
    for _, g in judgments.groupby("expert"):
        A = np.ones((n, n))
        for _, r in g.iterrows():
            i, j = idx[r["i"]], idx[r["j"]]
            A[i, j] = float(r["value"]); A[j, i] = 1 / float(r["value"])
        mats.append(A)
    A = np.exp(np.mean([np.log(M) for M in mats], axis=0))   # element-wise geometric mean (AIJ)
    vals, vecs = np.linalg.eig(A)
    k = np.argmax(vals.real); v = np.abs(vecs[:, k].real); v = v / v.sum()
    CI = (vals[k].real - n) / (n - 1); CR = CI / RI[n]
    return dict(zip(CRIT, v)), {"status": "AHP_GROUP", "CR": CR, "n_experts": len(mats)}


def entropy_weights(X: pd.DataFrame):
    R = normalise(X).fillna(0) + 1e-12
    P = R / R.sum()
    E = -(P * np.log(P)).sum() / np.log(len(R))
    d = 1 - E
    return (d / d.sum()).to_dict() if d.sum() > 0 else {k: 1 / 3 for k in CRIT}


# ----------------------------------------------------------------------------------------------
# evaluation of one period
# ----------------------------------------------------------------------------------------------
def evaluate_period(df, mode, regime_beta, cfg, F0, w, use_col, demand_col):
    """df rows = target days with Dhat from `use_col` and volumes from `demand_col`."""
    D = df[use_col].to_numpy(float)
    y = df[demand_col].to_numpy(float)
    wk = df["target_date"].dt.dayofweek.lt(5).to_numpy() & ~df["is_holiday"].to_numpy()
    rows, paths = [], {}
    for r in RULES:
        FN, FE, S = fares(r, D, F0, regime_beta, cfg["alpha"], cfg["c_up"], cfg["c_dn"], cfg["F_cap"])
        c = criteria(FN, FE, F0, w, y, wk, cfg["pi"])
        c["rule"] = r
        c["concession_rp_per_eligible_trip_mean"] = float((S @ w).mean())
        rows.append(c)
        paths[r] = np.round(np.concatenate([FN @ w, FE @ w]), 2)
    X = pd.DataFrame(rows).set_index("rule")
    # dedup: identical passenger-fare paths are one alternative
    cls = {}
    for r in RULES:
        rep = next((k for k in cls if np.allclose(paths[k], paths[r], atol=1.0)), r)
        cls.setdefault(rep, []).append(r)
    X["equivalence_class"] = [next(k for k, v in cls.items() if r in v) for r in X.index]
    return X


def select(X, weights, bounds):
    reps = X[X.index == X["equivalence_class"]]
    feas = reps[reps["tier1_pass"]]
    if len(feas) < 2:
        return (feas.index[0] if len(feas) else "A0"), pd.Series(dtype=float), "no admissible alternative to status quo"
    V = saw(normalise(feas[CRIT], bounds), weights)
    return V.idxmax(), V, "ranked"


def run(pred, fact, od, cfg, model, calib, evalp, betas, baselines=("overall", "daytype"), od_weighting="uniform"):
    pred = pred.copy()
    pred["target_date"] = pd.to_datetime(pred["target_date"]); pred["origin"] = pd.to_datetime(pred["origin"])
    fact = fact.copy(); fact["date"] = pd.to_datetime(fact["date"])
    out_rows, detail = [], []
    for mode, g in pred.groupby("mode"):
        mdl = model[mode] if isinstance(model, dict) else model   # per-mode frozen forecaster
        s = fact[fact["mode"] == mode].set_index("date")["passengers"].sort_index()
        F0, w = products(mode, od, od_weighting)
        # one forecast per target day: the most recent origin (weekly schedule = h 1..7 from that origin)
        g = g.sort_values("origin").drop_duplicates("target_date", keep="last").copy()
        dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
        g["daytype"] = dtype(g["target_date"])
        for bl in baselines:
            b = []
            for _, r in g.iterrows():
                hist = s[s.index <= r["origin"]]
                if bl == "daytype":
                    hist = hist[dtype(pd.Series(hist.index)) == r["daytype"]]
                b.append(hist.mean())
            g[f"b_{bl}"] = b
            g[f"Dhat_{bl}"] = g[mdl] / g[f"b_{bl}"]
            g[f"D_{bl}"] = g["y_true"] / g[f"b_{bl}"]
        g["is_holiday"] = g.get("is_holiday", pd.Series(False, index=g.index)).fillna(False).astype(bool)
        cal_df = g[g["target_date"].between(*calib)]
        ev_df = g[g["target_date"].between(*evalp)].dropna(subset=["y_true"])
        for beta in [None] + list(betas):
            regime = "current" if beta is None else f"reform_{beta:.2f}"
            bounds = None if beta is None else anchored_bounds(beta, cfg["pi"], F0, w, cfg["F_cap"])
            for bl in baselines:
                Xc = evaluate_period(cal_df, mode, beta, cfg, F0, w, f"Dhat_{bl}", mdl)
                s_star, Vc, status = select(Xc, cfg["weights"], bounds)
                Xe = evaluate_period(ev_df, mode, beta, cfg, F0, w, f"Dhat_{bl}", "y_true")   # forecast fares, realised demand
                Xo = evaluate_period(ev_df, mode, beta, cfg, F0, w, f"D_{bl}", "y_true")      # oracle fares
                s_oracle, Vo, _ = select(Xo, cfg["weights"], bounds)
                regret = np.nan
                if bounds is not None and status == "ranked":
                    Vall = saw(normalise(Xo[CRIT], bounds), cfg["weights"])
                    regret = float(Vall.get(s_oracle, np.nan) - Vall.get(s_star, np.nan))
                ent = entropy_weights(Xc.loc[Xc.index == Xc["equivalence_class"], CRIT]) if beta is not None else {}
                out_rows.append({"mode": mode, "regime": regime, "baseline": bl, "model": mdl,
                                 "status": status, "selected_rule_calibration": s_star,
                                 "oracle_rule_evaluation": s_oracle, "agreement": s_star == s_oracle,
                                 "regret_evaluation": regret,
                                 "evaluation_Q1": Xe.loc[s_star, "Q1"], "evaluation_Q2": Xe.loc[s_star, "Q2"],
                                 "evaluation_Q3": Xe.loc[s_star, "Q3"],
                                 "evaluation_tier1_pass": bool(Xe.loc[s_star, "tier1_pass"]),
                                 "entropy_weights_calibration": ent})
                for tag, X in (("calibration_forecast", Xc), ("evaluation_forecast", Xe), ("evaluation_oracle", Xo)):
                    detail.append(X.assign(mode=mode, regime=regime, baseline=bl, period=tag).reset_index())
    return pd.DataFrame(out_rows), pd.concat(detail, ignore_index=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--predictions", required=True)
    ap.add_argument("--fact", required=True)
    ap.add_argument("--calendar", required=True)
    ap.add_argument("--od", required=True)
    ap.add_argument("--model", default="rf_local", help="model name, or path to forecaster_selection.json")
    ap.add_argument("--calib", nargs=2, required=True, metavar=("START", "END"))
    ap.add_argument("--eval", nargs=2, required=True, metavar=("START", "END"))
    ap.add_argument("--betas", default="0.10,0.20")
    ap.add_argument("--alpha", type=float, default=0.10)
    ap.add_argument("--c-up", type=float, default=0.05)
    ap.add_argument("--c-down", type=float, default=0.10)
    ap.add_argument("--pi", type=float, default=0.2)
    ap.add_argument("--tau", type=float, default=0.10)
    ap.add_argument("--N", type=float, default=44)
    ap.add_argument("--Y-b40", type=float, required=True, help="Rp/person/month, from fact_socioeconomic")
    ap.add_argument("--od-weighting", default="uniform", choices=["uniform", "short", "long"])
    ap.add_argument("--ahp", default=None)
    ap.add_argument("--out-dir", required=True)
    a = ap.parse_args()
    cal = pd.read_csv(a.calendar, parse_dates=["date"])
    pred = pd.read_csv(a.predictions, parse_dates=["target_date", "origin"])
    hol = cal.set_index("date")[["is_national_holiday", "is_cuti_bersama"]].any(axis=1)
    pred["is_holiday"] = pred["target_date"].map(hol).fillna(False)
    weights, wmeta = ahp_weights(pd.read_csv(a.ahp) if a.ahp else None)
    cfg = dict(alpha=a.alpha, c_up=a.c_up, c_dn=a.c_down, pi=a.pi, F_cap=a.tau * a.Y_b40 / a.N, weights=weights)
    model = a.model
    if model.endswith(".json"):
        import json; model = json.load(open(model))["selected_per_mode"]
    S, D = run(pred, pd.read_csv(a.fact), pd.read_csv(a.od), cfg, model, tuple(a.calib), tuple(a.eval),
               [float(b) for b in a.betas.split(",")], od_weighting=a.od_weighting)
    out = Path(a.out_dir); out.mkdir(parents=True, exist_ok=True)
    S.assign(weights=str(weights), weight_status=wmeta["status"], CR=wmeta.get("CR")).to_csv(out / "decision_summary.csv", index=False)
    D.to_csv(out / "decision_detail.csv", index=False)
    print(S[["mode", "regime", "baseline", "status", "selected_rule_calibration", "oracle_rule_evaluation", "regret_evaluation"]].to_string(index=False))


if __name__ == "__main__":
    main()
