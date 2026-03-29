# Binance Futures Testnet Trading Bot

## Setup

1. Clone repo
2. Install dependencies:
   pip install -r requirements.txt

3. Add .env file:
   BINANCE_API_KEY=your_key
   BINANCE_API_SECRET=your_secret
   BASE_URL=https://testnet.binancefuture.com

## Run

### Market Order
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

### Limit Order
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 60000

## Features
- Market & Limit Orders
- CLI Input Validation
- Logging (trading_bot.log)
- Error Handling

## Assumptions
- Using Binance Futures Testnet
- Only USDT-M pairs supported
