# Telegram Signal Trading Bot (Signal Only)

This project sends trading signals to Telegram without executing real trades.

## Features
- Download candles from Binance using CCXT
- Basic EMA crossover strategy
- Sends BUY/SELL signals to Telegram
- Only triggers on CLOSED candles
- Modular architecture

## Setup

1. Install dependencies

pip install ccxt pandas requests python-dotenv

2. Configure `.env`

TELEGRAM_BOT_TOKEN=your_token
TELEGRAM_CHAT_ID=your_chat_id

3. Run

python main_live.py
