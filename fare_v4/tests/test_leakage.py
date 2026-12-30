"""Leakage test: with y = day number, every feature value must come from a date <= origin."""
import sys
from pathlib import Path
import numpy as np, pandas as pd
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
import forecast_backtest as fb

dates = pd.date_range("2024-01-01", "2024-12-31")
y = pd.Series(np.arange(len(dates), dtype=float) + 1, index=dates)   # value encodes its own date
cal = pd.read_csv(ROOT / "out/dim_calendar.csv"); cal["date"] = pd.to_datetime(cal["date"])
for L in (0, 1, 3):
    for h in range(L + 1, L + 8):
        d = fb.design(y, cal, h, "transjakarta", fb.FEATURE_SETS["primary"]).dropna()
        origin_val = y.reindex(d["origin"]).values
        val_cols = [c for c in d.columns if c.startswith(("lag", "y_last", "mean7"))]
        assert (d[val_cols].max(axis=1).values <= origin_val + 1e-9).all(), (L, h)
        assert (d["target_date"] - d["origin"]).dt.days.eq(h).all()
# training rows never have target after origin
P, _ = fb.run(pd.DataFrame({"date": dates, "mode": "transjakarta", "passengers": 1000 + 50 * np.sin(np.arange(len(dates)))}),
              cal.assign(date=cal["date"].dt.strftime("%Y-%m-%d")), ["transjakarta"], "2024-06-02", "2024-06-30", latency=1, n_trees=10)
assert (P["target_date"] > P["origin"]).all()
sel = fb.select_model(P, "2024-06-20")
assert pd.Timestamp(sel["last_dev_target"]) <= pd.Timestamp("2024-06-20")
print("leakage tests passed;", sel["selected_per_mode"])
