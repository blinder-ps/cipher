# Cipher — Liquidity Hunter

TradingView webhook receiver that routes signals to Discord channels by timeframe and confidence.

## Setup

```bash
python -m venv venv
venv\Scripts\activate          # Windows
pip install -r requirements.txt
copy .env.example .env         # then add your Discord webhook URLs
```

## Run

From the project root:

```bash
uvicorn main:app --app-dir App --reload --port 8000
```

Expose locally for TradingView (example with ngrok):

```bash
ngrok http 8000
```

Webhook URL: `https://<your-tunnel>/webhook`

## Optional: generate Discord webhooks

Set `DISCORD_BOT_TOKEN` in `.env`, then:

```bash
pip install discord.py
python setup_webhooks.py
```

## Signal routing

| Timeframe | Discord channel |
|-----------|-----------------|
| 1m        | Scalping        |
| 5m        | Intraday        |
| 30m       | Cipher          |
| 4H        | Swing           |
| ADX > 25  | Elite (filter)  |
