# Binance Futures Testnet Trading Bot

A simplified Python trading bot that places Market and Limit orders on the Binance Futures Testnet (USDT-M).

## Features
- Place Market and Limit orders.
- Supports both BUY and SELL sides.
- Validates user input before sending to the API.
- Beautiful CLI UX with formatted output and tables.
- Detailed logging of API requests, responses, and errors.

## Setup

1. **Clone or Download** this repository.
2. **Create a virtual environment (optional but recommended):**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use: venv\Scripts\activate
   ```
3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
4. **Configure API Keys:**
   Create a `.env` file in the root directory (where `cli.py` is located) with your testnet credentials:
   ```env
   BINANCE_API_KEY=your_testnet_api_key
   BINANCE_API_SECRET=your_testnet_api_secret
   ```

## How to Run

Use the command line interface to place orders.

**View help:**
```bash
python cli.py --help
```

**Place a MARKET order:**
```bash
python cli.py order --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01
```

**Place a LIMIT order:**
```bash
python cli.py order --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 65000
```

## Logs
All API requests, responses, and errors are logged to `trading_bot.log` in the current directory.

## Assumptions
- Uses the `requests` library directly rather than `python-binance` for a lighter dependency footprint and better educational understanding of the API.
- Only interacts with the USDT-M Testnet (`https://testnet.binancefuture.com`).
- The user provides valid API credentials.
