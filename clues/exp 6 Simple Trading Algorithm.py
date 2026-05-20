# EXPERIMENT 6
# Developing and Backtesting a Simple Trading Algorithm

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)

dates = pd.date_range(start='2024-01-01', periods=500)
prices = 100 + np.cumsum(np.random.normal(0, 1, 500))
df = pd.DataFrame({
    'Date': dates,
    'Close': prices
})

df.set_index('Date', inplace=True)
df['SMA_10'] = df['Close'].rolling(window=10).mean()
df['SMA_30'] = df['Close'].rolling(window=30).mean()
df['Signal'] = 0

for i in range(30, len(df)):
    if df['SMA_10'].iloc[i] > df['SMA_30'].iloc[i]:
        df.loc[df.index[i], 'Signal'] = 1
    else:
        df.loc[df.index[i], 'Signal'] = 0

df['Position'] = df['Signal'].diff()

for i in range(len(df)):
    if df['Position'].iloc[i] == 1:
        print(f"BUY on {df.index[i].date()} at price {df['Close'].iloc[i]:.2f}")

    elif df['Position'].iloc[i] == -1:
        print(f"SELL on {df.index[i].date()} at price {df['Close'].iloc[i]:.2f}")

df['Market_Returns'] = df['Close'].pct_change()
df['Strategy_Returns'] = df['Market_Returns'] * df['Signal'].shift(1)
df['Cumulative_Market_Returns'] = (
    1 + df['Market_Returns']
).cumprod()
df['Cumulative_Strategy_Returns'] = (
    1 + df['Strategy_Returns']
).cumprod()

strategy_total_return = (
    df['Cumulative_Strategy_Returns'].iloc[-1] - 1
) * 100
market_total_return = (
    df['Cumulative_Market_Returns'].iloc[-1] - 1
) * 100
sharpe_ratio = (
    df['Strategy_Returns'].mean() /
    df['Strategy_Returns'].std()
) * np.sqrt(252)
rolling_max = (
    df['Cumulative_Strategy_Returns']
    .cummax()
)
drawdown = (
    df['Cumulative_Strategy_Returns'] /
    rolling_max
) - 1

max_drawdown = drawdown.min() * 100
print("\nPerformance Metrics\n")
print(f"Strategy Total Return : {strategy_total_return:.2f}%")
print(f"Market Total Return   : {market_total_return:.2f}%")
print(f"Sharpe Ratio          : {sharpe_ratio:.2f}")
print(f"Maximum Drawdown      : {max_drawdown:.2f}%")

plt.figure(figsize=(14, 7))
plt.plot(
    df.index,
    df['Close'],
    label='Closing Price'
)
plt.plot(
    df.index,
    df['SMA_10'],
    label='10-Day SMA'
)
plt.plot(
    df.index,
    df['SMA_30'],
    label='30-Day SMA'
)
plt.plot(
    df[df['Position'] == 1].index,
    df['SMA_10'][df['Position'] == 1],
    '^',
    markersize=10,
    label='BUY SIGNAL'
)
plt.plot(
    df[df['Position'] == -1].index,
    df['SMA_10'][df['Position'] == -1],
    'v',
    markersize=10,
    label='SELL SIGNAL'
)
plt.title('SMA Crossover Trading Strategy')
plt.xlabel('Date')
plt.ylabel('Price')
plt.legend()
plt.grid(True)
plt.show()
plt.figure(figsize=(14, 7))
plt.plot(
    df.index,
    df['Cumulative_Market_Returns'],
    label='Buy & Hold Returns'
)
plt.plot(
    df.index,
    df['Cumulative_Strategy_Returns'],
    label='Strategy Returns'
)
plt.title('Backtesting Performance Comparison')
plt.xlabel('Date')
plt.ylabel('Cumulative Returns')
plt.legend()
plt.grid(True)
plt.show()