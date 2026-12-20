# Crypto Price Checker (Binance API)
A simple Python CLI application built with Object-Oriented Programming (OOP) to fetch real-time cryptocurrency prices using the public Binance REST API.

## Features
- Fetches real-time market price for any cryptocurrency paired with USDT.
- Case-insensitive user input validation.
- Double-level error handling: catches both network issues (`ConnectionError`) and invalid symbol responses from Binance API.
- Added continuous interactive prompt allowing users to query multiple cryptocurrencies until typing `'exit'`.
- Refactored `BinanceClient` to decouple business logic from user interface (UI), returning structured response strings instead of internal printing.

## Requirements
- Python 3.x
- `requests` library

## Installation & Setup
1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/crypto-price-checker.git
   cd crypto-price-checker
   ```
2. Install dependencies:
   ```bash
   pip install requests
   ```
3. Run the script:
   ```bash
   python main.py
   ```
 
   

