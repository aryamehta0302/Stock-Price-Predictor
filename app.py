from flask import Flask, render_template, request
from model import predict_stock_price, get_live_prices, suggest_tickers
import yfinance as yf
from flask import jsonify

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    suggestions = []
    error = None

    if request.method == 'POST':
        user_input = request.form['ticker']
        ticker = user_input.strip().upper()

        # Validate ticker existence
        try:
            data = yf.Ticker(ticker).info
            if 'regularMarketPrice' not in data:
                raise ValueError
        except Exception:
            suggestions = suggest_tickers(ticker)
            if not suggestions:
                error = f"Invalid ticker '{ticker}' and no close matches found."
            return render_template('index.html', suggestions=suggestions, error=error)

        # Safe prediction
        try:
            result = predict_stock_price(ticker)
        except ValueError as e:
            return render_template('index.html', error=str(e))

        live_prices = get_live_prices(ticker)
        return render_template('result.html', ticker=ticker, **result, **live_prices)

    return render_template('index.html', suggestions=suggestions, error=error)

if __name__ == '__main__':
    app.run(debug=True)

@app.route("/api/live")
def api_live():
    ticker = request.args.get("ticker", "").upper().strip()
    if not ticker:
        return jsonify({"error": "ticker required"}), 400
    try:
        data = yf.Ticker(ticker).info
        return jsonify({
            "price": data.get("regularMarketPrice"),
            "open": data.get("regularMarketOpen"),
            "high": data.get("regularMarketDayHigh"),
            "low": data.get("regularMarketDayLow"),
            "volume": data.get("regularMarketVolume"),
            "currency": data.get("currency", "USD"),
            "market_state": data.get("marketState", "CLOSED"),  # "REGULAR", "CLOSED", etc.
            "time": data.get("regularMarketTime")
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500
