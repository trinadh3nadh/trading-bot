# Binance Futures Testnet Trading Bot

## 📌 Overview

This project is a **Python-based CLI trading bot** that interacts with the **Binance Futures Testnet (USDT-M)** to place and manage orders.

The application is designed with a **modular architecture**, robust **input validation**, structured **logging**, and **error handling**, ensuring reliability and clarity.

---

## 🚀 Features

* Place **MARKET** and **LIMIT** orders
* Supports both **BUY** and **SELL**
* CLI-based interaction using `Typer`
* Input validation (side, order type, quantity, price)
* Structured logging of:

  * API requests
  * API responses
  * Errors
* Exception handling for:

  * Invalid inputs
  * API errors
  * Network failures
* **Order lifecycle tracking** (post-order polling to fetch updated status)

---

## 🧠 Approach & Design

### 1. Modular Architecture

The project is structured into separate layers:

* **Client Layer (`client.py`)**

  * Handles Binance API connection
  * Loads API keys securely from `.env`

* **Order Layer (`orders.py`)**

  * Contains business logic for placing orders
  * Handles MARKET and LIMIT order execution
  * Implements post-order polling to fetch updated status

* **Validation Layer (`validators.py`)**

  * Validates user inputs before API calls

* **Logging Layer (`logging_config.py`)**

  * Centralized logging using `loguru`
  * Logs stored in `logs/trading_bot.log`

* **CLI Layer (`cli.py`)**

  * User interface via command-line
  * Accepts parameters and prints outputs

---

### 2. Order Execution Flow

1. User provides CLI inputs:

   * Symbol
   * Side (BUY/SELL)
   * Order Type (MARKET/LIMIT)
   * Quantity
   * Price (for LIMIT)

2. Inputs are validated

3. Order is sent to Binance Futures Testnet

4. Initial response is logged

5. System waits briefly and fetches updated order status

6. Final output is displayed to user

---

### 3. Handling Exchange Constraints

The bot accounts for real-world trading constraints:

* Minimum notional value (~100 USDT)
* Price filters for limit orders
* Delayed execution in testnet environment

---

## ⚙️ Setup Instructions

### 1. Clone Repository

```bash
git https://github.com/trinadh3nadh/trading-bot/
cd trading_bot
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Create `.env` File

```env
API_KEY=your_testnet_api_key
API_SECRET=your_testnet_secret
```

---

## ▶️ Usage

### 🔹 MARKET Order

```bash
python cli.py BTCUSDT BUY MARKET 0.002
```

### 🔹 LIMIT Order

```bash
python cli.py BTCUSDT SELL LIMIT 0.002 --price 70000
```

---

## 📊 Example Outputs

### ✅ MARKET Order Output

```text
===== ORDER SUMMARY =====
Symbol: BTCUSDT
Side: BUY
Type: MARKET
Quantity: 0.002

===== ORDER RESPONSE =====
Order ID: 13020274414
Status: FILLED
Executed Qty: 0.002
Avg Price: 64890.12

✅ Order placed successfully!
```

---

### ✅ LIMIT Order Output

```text
===== ORDER SUMMARY =====
Symbol: BTCUSDT
Side: SELL
Type: LIMIT
Quantity: 0.002
Price: 70000

===== ORDER RESPONSE =====
Order ID: 13020274638
Status: NEW
Executed Qty: 0.0000
Avg Price: 0.00

✅ Order placed successfully!
```

---

## ⚠️ Notes on Output Behavior

* `Status = NEW` → Order is placed but not yet executed
* `Executed Qty = 0` → Order not filled yet
* `Avg Price = 0` → No execution has occurred

This is expected for:

* LIMIT orders not matching market price
* Testnet delays for MARKET orders

---

## 📁 Project Structure

```bash
trading_bot/
├── bot/
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   ├── logging_config.py
│   └── __init__.py
│
├── cli.py
├── requirements.txt
├── README.md
├── .env.example
└── logs/
    └── trading_bot.log
```

---

## 🧾 Logs

All API activity is logged in:

```bash
logs/trading_bot.log
```

Includes:

* Order requests
* API responses
* Errors

---

## 🔮 Future Improvements

* Stop-loss / take-profit orders
* Risk management & position sizing
* Real-time WebSocket order tracking
* PnL calculation
* UI dashboard

---

## ✅ Conclusion

This project demonstrates:

* Clean code architecture
* Practical API integration
* Understanding of trading systems
* Robust handling of real-world constraints

---
