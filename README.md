# FXBridge

Telegram bot that tells you how many Thai baht you get for a given amount of rubles when you move money through USDT: buy USDT on Bybit P2P, transfer it, sell on Bitkub and withdraw THB. Fees are included in the result.

Python · python-telegram-bot · Docker

## How it works

```
RUB ──Bybit P2P──▶ USDT ──transfer (−1 USDT)──▶ Bitkub ──spot──▶ THB ──withdraw (−20 THB)──▶ result
```

1. Fetches the best RUB/USDT P2P offers on Bybit.
2. Subtracts the fixed USDT transfer fee.
3. Converts USDT to THB at the current Bitkub spot rate.
4. Subtracts the THB withdrawal fee and replies with the final amount.

## Project structure

```
app/
├── bot/bot.py              # Telegram handlers: /start, amount input
├── exchanges/
│   ├── base.py             # Common exchange interface
│   ├── bybit.py            # Bybit P2P: RUB per USDT
│   └── bitkub.py           # Bitkub spot: THB per USDT
└── services/arbitrage.py   # Conversion chain and fees
```

## Run

```bash
export TELEGRAM_BOT_API=<token from @BotFather>

# locally
pip install -r requirements.txt
python -m app.bot.bot

# or in Docker
docker build -t fxbridge .
docker run -e TELEGRAM_BOT_API fxbridge
```

Send the bot an amount in rubles and it replies with the THB you will receive.

## License

MIT
