# Crypto Price Checker (Binance API)

A Python CLI application and Telegram bot built with Object-Oriented Programming (OOP) to fetch real-time cryptocurrency prices using the public Binance REST API.

## Features
- Fetches real-time market price for any cryptocurrency paired with USDT.
- Two interfaces: a Telegram bot powered by `aiogram 3` and a continuous interactive CLI prompt (type `exit` to quit).
- Interactive reply keyboard in Telegram for quick coin selection (`BTC`, `ETH`, `SOL`, `BNB`, `DOGE`) with an input field placeholder.
- Case-insensitive user input validation.
- Double-level error handling: catches both network issues (`ConnectionError`) and invalid symbol responses from the Binance API.
- Decoupled architecture: `BinanceClient` in `crypto.py` handles API logic and returns structured response strings, separated from the bot interface in `bot.py`.

## Requirements
- Python 3.x
- `requests`
- `aiogram` (for the Telegram bot)
- `python-dotenv` (for the Telegram bot)

## Installation & Setup
1. Clone the repository:
   ```bash
   git clone [https://github.com/KDB00M/Crypto-Price-Checker-Binance-API-.git](https://github.com/KDB00M/Crypto-Price-Checker-Binance-API-.git)
   cd Crypto-Price-Checker-Binance-API-
   ```
2. Install dependencies:
   ```bash
   pip install requests aiogram python-dotenv
   ```
3. Run the application:
   - **Telegram bot:**
     ```bash
     python bot.py
     ```
   - **CLI mode:**
     ```bash
     python crypto.py
     ```
   

