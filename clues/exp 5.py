import yfinance as yf
import pandas as pd, numpy as np
import matplotlib.pyplot as plt
from statsmodels.tsa.regime_switching.markov_regression import MarkovRegression

# Step 1: Download data (with MultiIndex fix)
ticker = '^NSEI'
raw = yf.download(ticker, start='2020-01-01', end='2024-12-31', auto_adjust=True)

if isinstance(raw.columns, pd.MultiIndex):
    raw.columns = raw.columns.get_level_values(0)

# Fallback ticker if NSEI fails
if raw.empty:
    ticker = '^BSESN'
    raw = yf.download(ticker, start='2020-01-01', end='2024-12-31', auto_adjust=True)
    if isinstance(raw.columns, pd.MultiIndex):
        raw.columns = raw.columns.get_level_values(0)

print(raw.head())

# Step 2: Preprocess — log returns
data = raw[['Close']].copy()
data.dropna(inplace=True)
data['Returns'] = np.log(data['Close'] / data['Close'].shift(1))
data.dropna(inplace=True)
print(data.head())

# Step 3: Plot closing prices
plt.figure(figsize=(12, 5))
plt.plot(data.index, data['Close'])
plt.title(f'{ticker} Closing Price')
plt.xlabel('Date'); plt.ylabel('Price'); plt.grid(True); plt.show()

# Step 4: Fit Markov Regime Switching Model
returns = data['Returns'].squeeze()   # ensure 1D Series
model   = MarkovRegression(returns, k_regimes=2, trend='c', switching_variance=True)
result  = model.fit()
print(result.summary())

# Step 5: Smoothed probabilities
probs = result.smoothed_marginal_probabilities
data['Bearish_Prob'] = probs[0].values
data['Bullish_Prob']  = probs[1].values
print(data[['Bearish_Prob', 'Bullish_Prob']].tail())

# Step 6: Label regimes
data['Regime'] = np.where(data['Bullish_Prob'] > data['Bearish_Prob'], 1, 0)
print(data[['Close', 'Returns', 'Regime']].tail())

# Step 7: Plot regime probabilities
plt.figure(figsize=(12, 5))
plt.plot(data.index, data['Bearish_Prob'], label='Bearish Probability')
plt.plot(data.index, data['Bullish_Prob'],  label='Bullish Probability')
plt.title('Markov Regime Switching Probabilities')
plt.xlabel('Date'); plt.ylabel('Probability')
plt.legend(); plt.grid(True); plt.show()

# Step 8: Plot price with detected regimes
bullish = data[data['Regime'] == 1]
bearish = data[data['Regime'] == 0]
plt.figure(figsize=(14, 6))
plt.scatter(bullish.index, bullish['Close'], color='green', label='Bullish Regime', s=10)
plt.scatter(bearish.index, bearish['Close'], color='red',   label='Bearish Regime', s=10)
plt.plot(data.index, data['Close'], color='black', alpha=0.3)
plt.title(f'{ticker} Market Regimes using Markov Switching Model')
plt.xlabel('Date'); plt.ylabel('Closing Price')
plt.legend(); plt.grid(True); plt.show()

# Step 9: Transition probability matrix
print("Transition Probability Matrix:")
print(result.regime_transition)