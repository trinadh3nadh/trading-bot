# Binance Futures Testnet Trading Bot

## Features
- Place MARKET and LIMIT orders
- Supports BUY and SELL
- CLI-based input
- Logging of API calls and errors
- Structured modular code

## Setup

```bash
git clone #my repo
cd trading_bot
pip install -r requirements.txt

Create .env file:

API_KEY=your_key
API_SECRET=your_secret

Run Examples
MARKET Order
python cli.py trade BTCUSDT BUY MARKET 0.001

LIMIT Order
python cli.py trade BTCUSDT SELL LIMIT 0.001 --price 60000

Logs

Logs are stored in:

logs/trading_bot.log


