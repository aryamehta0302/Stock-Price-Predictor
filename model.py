import yfinance as yf
import pandas as pd
import difflib
from xgboost import XGBRegressor
from sklearn.model_selection import train_test_split
import os
import matplotlib
matplotlib.use('Agg')  # Non-GUI backend
import matplotlib.pyplot as plt

# ✅ Suggest similar tickers
def suggest_tickers(user_input):
    tickers = [
        "AAPL", "MSFT", "GOOG", "AMZN", "TSLA",
        "RELIANCE.NS", "TCS.NS", "INFY.NS", "HDFCBANK.NS", "SBIN.NS"
    ]
    return difflib.get_close_matches(user_input, tickers, n=3, cutoff=0.4)

# ✅ Predict stock price and generate chart safely
def predict_stock_price(ticker):
    # Fetch data
    try:
        data = yf.download(ticker, period='6mo', interval='1d', progress=False)
    except Exception:
        raise ValueError(f"Error fetching data for '{ticker}'. Please check your internet connection or ticker symbol.")

    # ✅ Check if data exists
    if data is None or data.empty:
        raise ValueError(f"No data found for '{ticker}'. Please check the ticker symbol.")

    # ✅ Flatten MultiIndex columns if needed
    if isinstance(data.columns, pd.MultiIndex):
        data.columns = ['_'.join([str(i) for i in col if i]) for col in data.columns]

    # ✅ Convert columns to lowercase strings
    cols = [str(c).lower() for c in data.columns]

    # ✅ Check for 'close' existence
    close_candidates = [c for c in cols if 'close' in c]
    if not close_candidates:
        raise ValueError(f"Downloaded data for '{ticker}' has no 'Close' column. Try another ticker.")

    # ✅ Normalize name to 'Close'
    close_col = [c for c in data.columns if 'close' in str(c).lower()][0]
    data = data.rename(columns={close_col: 'Close'})

    # ✅ Drop NaNs
    data = data.dropna(subset=['Close'])
    if data.shape[0] < 10:
        raise ValueError(f"Not enough data points for '{ticker}' to make a prediction.")

    data.index = pd.to_datetime(data.index)

    # ✅ Get metadata
    info = yf.Ticker(ticker).info
    currency = info.get('currency', 'USD')
    region = info.get('exchange', 'N/A')
    symbol_map = {'USD': '$', 'INR': '₹', 'JPY': '¥', 'EUR': '€', 'GBP': '£'}
    currency_symbol = symbol_map.get(currency, '')

    # ✅ Prepare features
    data['Day'] = range(len(data))
    X = data[['Day']]
    y = data['Close']

    # ✅ Train model
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.1, shuffle=False)
    model = XGBRegressor(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)

    # ✅ Predict next day
    next_day = pd.DataFrame({'Day': [len(data)]})
    predicted_price = float(model.predict(next_day)[0])

    # ✅ Plot
    plt.figure(figsize=(10, 5))
    plt.plot(data.index[-90:], data['Close'][-90:], label='Closing Price', color='royalblue', linewidth=2)
    plt.scatter(data.index[-1] + pd.Timedelta(days=1), predicted_price,
                color='gold', marker='*', s=200,
                label=f"Predicted: {currency_symbol}{predicted_price:.2f}")
    plt.title(f"{ticker} — Next Day Prediction", fontsize=14, weight='bold')
    plt.xlabel("Date")
    plt.ylabel(f"Price ({currency_symbol})")
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()

    # ✅ Save plot
    graphs_dir = os.path.join(os.path.dirname(__file__), 'static', 'graphs')
    os.makedirs(graphs_dir, exist_ok=True)
    file_name = f"{ticker}_plot.png"
    file_path = os.path.join(graphs_dir, file_name)
    plt.savefig(file_path, transparent=False)
    plt.close()

    return {
        'predicted_price': round(predicted_price, 2),
        'currency': currency,
        'currency_symbol': currency_symbol,
        'region': region,
        'graph_path': f"graphs/{file_name}"
    }

# ✅ Live prices
def get_live_prices(selected):
    tickers = [selected, "MSFT", "GOOG"]
    prices = {}
    for t in tickers:
        try:
            info = yf.Ticker(t).info
            prices[t] = info.get('regularMarketPrice', 'N/A')
        except:
            prices[t] = 'N/A'
    return {'live_prices': prices}
