<h1 align="center">💹 Stock Price Predictor</h1>
<p align="center"><em>AI-powered web app for real-time stock predictions and live analytics</em></p>

<p align="center">
  <a href="https://www.python.org/"><img src="https://img.shields.io/badge/Python-3.10+-blue.svg?logo=python&logoColor=white" alt="Python"></a>
  <a href="https://flask.palletsprojects.com/"><img src="https://img.shields.io/badge/Flask-2.0+-black.svg?logo=flask" alt="Flask"></a>
  <a href="https://github.com/aryamehta0302/stock-price-predictor/blob/main/LICENSE"><img src="https://img.shields.io/github/license/aryamehta0302/stock-price-predictor" alt="License"></a>
</p>

<p align="center">
  <img src="https://img.shields.io/github/repo-size/aryamehta0302/stock-price-predictor?color=blue" alt="Repo Size">
  <img src="https://img.shields.io/github/last-commit/aryamehta0302/stock-price-predictor?logo=git&color=orange" alt="Last Commit">
  <img src="https://visitor-badge.laobi.icu/badge?page_id=aryamehta0302.stock-price-predictor" alt="Visitors">
</p>

---

## 🚀 Overview

The **Stock Price Predictor** is a luxurious and intelligent web application that:
- 🔮 Predicts **future stock prices** using **XGBoost**
- 📊 Displays **real-time metrics** (Open, High, Low, Volume)
- 💹 Auto-refreshes live prices and charts when **market is open**
- 🕓 Detects and stops updates when **market is closed**
- 🌙 Supports **light/dark themes** with iPhone-style toggle
- 📱 Fully **responsive design** for mobile and desktop

---

## ✨ Features

| Feature | Description |
|----------|-------------|
| 🔮 **ML Prediction** | Predicts next-day closing price using XGBoost |
| 💹 **Live Updates** | Refreshes data every 15s during market hours |
| 🕓 **Market Aware** | Stops refreshing when market closes |
| 📈 **Chart Refresh** | Auto reloads chart every 60s |
| 📊 **Extra Metrics** | Displays Open, High, Low, Volume |
| 🌙 **Dark/Light Mode** | Sleek iPhone-style theme toggle |
| 📱 **Responsive UI** | Optimized for all screen sizes |
| 🧠 **Smart Suggestions** | Suggests correct ticker if not found |

---

## 🧠 Tech Stack

| Layer | Technology |
|-------|-------------|
| Backend | 🧪 Flask (Python) |
| ML Model | 🤖 XGBoost |
| Data Source | 📡 Yahoo Finance (`yfinance`) |
| Frontend | 🎨 HTML, CSS, JavaScript |
| Charts | 📈 Matplotlib (PNG auto-refresh) |

---

## ⚙️ Installation

```bash
# 1️⃣ Clone the repository
git clone https://github.com/aryamehta0302/stock-price-predictor.git
cd stock-price-predictor

# 2️⃣ Create virtual environment
python -m venv venv
# Activate it
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# 3️⃣ Install dependencies
pip install -r requirements.txt

# 4️⃣ Run the app
python app.py
```

Visit 👉 **http://127.0.0.1:5000**

---

## 📡 Live API Endpoint

| Endpoint | Description |
|----------|-------------|
| `/` | Home page for ticker search |
| `/result` | Shows prediction, metrics, chart |
| `/api/live?ticker=AAPL` | Returns JSON with live price, metrics, market state |

**Auto-refresh:**  
- 🔁 Price + metrics every **15 seconds**  
- 📊 Chart image every **60 seconds**  
- ⏹ Stops updates when market closes

---

## 🧠 ML Model Logic

- Fetches **6 months** of daily stock data  
- Trains **XGBoost Regressor** on `Close` price sequence  
- Predicts **next-day price**  
- Displays **predicted value**, **currency**, and **region**

---

## 📱 Responsive Design

- ✅ Mobile-first design  
- ✅ Flex-based responsive cards  
- ✅ Navigation adapts on smaller screens  

---

## 🧾 Requirements

```text
flask
yfinance
xgboost
matplotlib
pandas
numpy
```

Install with:
```bash
pip install -r requirements.txt
```

---

## 🧱 File Structure

```
stock_price_predictor/
│
├── app.py                # Flask backend
├── model.py              # ML + prediction
├── requirements.txt
│
├── static/
│   ├── style.css         # Themes + responsiveness
│   ├── theme.js          # Dark/Light mode
│   └── charts/           # Saved chart images
│
├── templates/
│   ├── index.html        # Home UI
│   └── result.html       # Results UI
│
└── README.md
```

---

## 📈 Smart Live Updates

- ⏱ 15s refresh for prices/metrics  
- ⏱ 60s refresh for charts  
- 🕓 Auto-stops when `marketState != REGULAR`  
- 🔔 Shows **Market Closed** message gracefully  

---

## 💡 Future Enhancements

- 📅 Historical comparison chart  
- 🔔 Price alerts & notifications  
- ☁️ Cloud deployment (Render / Railway)  
- 🕹 Real-time WebSocket updates  
- 📊 Portfolio & watchlist tracking  

---

## 🧑‍💻 Author

**[Arya Mehta](https://github.com/aryamehta0302)**  
💻 AI / ML Developer | ⚡ Full Stack | 💹 Finance Enthusiast  

⭐ **Star this repo** if you like it!

---

<p align="center">
  Made with ❤️ using <b>Flask</b> • <b>Python</b> • <b>XGBoost</b>
</p>
