import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# — 1. Synthetic Price Data ————————————————————————
np.random.seed(7)
dates   = pd.date_range("2022-01-01", periods=500, freq="B")
prices  = 100 + np.cumsum(np.random.randn(500) * 1.2)
df      = pd.DataFrame({"Close": prices}, index=dates)
df["Returns"] = df["Close"].pct_change()

# — 2. Risk Techniques ————————————————————————————

# A) Value at Risk (VaR) — 95% confidence
VaR_95 = np.percentile(df["Returns"].dropna(), 5)

# B) Conditional VaR / Expected Shortfall
CVaR_95 = df["Returns"][df["Returns"] <= VaR_95].mean()

# C) Position Sizing via Kelly Criterion
win_rate = (df["Returns"] > 0).mean()
avg_win  = df["Returns"][df["Returns"] > 0].mean()
avg_loss = abs(df["Returns"][df["Returns"] < 0].mean())
kelly    = win_rate / avg_loss - (1 - win_rate) / avg_win
kelly    = max(0.05, min(kelly, 0.25))        # floor 5%, cap 25%

# D) Stop-Loss & Take-Profit (2% / 4%)
stop_loss   = -0.02
take_profit =  0.04

# E) Strategy with Risk Controls applied
capital      = 1.0
equity_curve = [capital]
position     = 0
entry_price  = None

for ret in df["Returns"].dropna():
    if position == 0:
        position    = kelly          # size by Kelly
        entry_price = 0.0
        cumret      = 0.0
    else:
        cumret += ret
        # exit on stop-loss or take-profit
        if cumret <= stop_loss or cumret >= take_profit:
            capital    *= (1 + position * cumret)
            position    = 0
            entry_price = None
        else:
            capital *= (1 + position * ret)
    equity_curve.append(capital)

equity = pd.Series(equity_curve[:len(df)], index=df.index)

# — 3. Performance Metrics ————————————————————————
total_ret = equity.iloc[-1] - 1
ann_ret   = (1 + total_ret) ** (252 / len(df)) - 1
daily_ret = equity.pct_change().dropna()
sharpe    = daily_ret.mean() / daily_ret.std() * np.sqrt(252)
max_dd    = ((equity / equity.cummax()) - 1).min()

print("=" * 42)
print("  RISK-MANAGED BACKTEST RESULTS")
print("=" * 42)
print(f"  VaR  (95%)       : {VaR_95:>8.2%}")
print(f"  CVaR (95%)       : {CVaR_95:>8.2%}")
print(f"  Kelly Fraction   : {kelly:>8.2%}")
print(f"  Stop-Loss        : {stop_loss:>8.2%}")
print(f"  Take-Profit      : {take_profit:>8.2%}")
print("-" * 42)
print(f"  Total Return     : {total_ret:>8.2%}")
print(f"  Ann. Return      : {ann_ret:>8.2%}")
print(f"  Sharpe Ratio     : {sharpe:>8.2f}")
print(f"  Max Drawdown     : {max_dd:>8.2%}")
print("=" * 42)

# — 4. Plot ——————————————————————————————————————
fig, axes = plt.subplots(3, 1, figsize=(12, 9))

# Equity curve
axes[0].plot(equity, color="steelblue", lw=1.8, label="Risk-Managed Equity")
axes[0].fill_between(equity.index, 1, equity, alpha=0.15, color="steelblue")
axes[0].axhline(1, color="gray", lw=0.8, linestyle="--")
axes[0].set_title("Equity Curve (with Risk Controls)"); axes[0].legend(); axes[0].grid(alpha=0.3)

# Return distribution + VaR
r = df["Returns"].dropna()
axes[1].hist(r, bins=50, color="slategray", edgecolor="white", alpha=0.8)
axes[1].axvline(VaR_95,  color="orange", lw=2, label=f"VaR 95%  {VaR_95:.2%}")
axes[1].axvline(CVaR_95, color="red",    lw=2, label=f"CVaR 95% {CVaR_95:.2%}")
axes[1].set_title("Return Distribution with VaR & CVaR"); axes[1].legend(); axes[1].grid(alpha=0.3)

# Drawdown
drawdown = (equity / equity.cummax()) - 1
axes[2].fill_between(drawdown.index, drawdown, 0, color="crimson", alpha=0.5)
axes[2].set_title(f"Drawdown  (Max: {max_dd:.2%})"); axes[2].grid(alpha=0.3)

plt.tight_layout()
plt.show()