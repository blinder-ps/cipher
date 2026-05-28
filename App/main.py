from fastapi import FastAPI, Request
import requests
import os
from dotenv import load_dotenv
from datetime import datetime

load_dotenv()
app = FastAPI()

# === WEBHOOKS ===
WEBHOOKS = {
    "scalp": os.getenv("DISCORD_WEBHOOK_SCALPING_SIGNALS"),
    "intraday": os.getenv("DISCORD_WEBHOOK_INTRADAY_SIGNALS"),
    "cipher": os.getenv("DISCORD_WEBHOOK_CIPHER_SIGNALS"),
    "swing": os.getenv("DISCORD_WEBHOOK_SWING_SIGNALS"),
    "elite": os.getenv("DISCORD_WEBHOOK_ELITE_SIGNALS"),
}

# === TIMEFRAME FORMAT ===
def format_tf(tf):
    mapping = {
        "1": "1m",
        "5": "5m",
        "15": "15m",
        "30": "30m",
        "60": "1H",
        "240": "4H",
        "D": "1D"
    }
    return mapping.get(str(tf), tf)

# === SYMBOL ICONS ===
def get_symbol_icon(symbol):
    symbol = symbol.upper()

    icons = {
        "XAUUSD": "https://s3-symbol-logo.tradingview.com/metal/gold--600.png",
        "US100": "https://s3-symbol-logo.tradingview.com/indices/nasdaq-100--600.png",
    }

    return icons.get(symbol, "")

# === LIMITS ===
limits = {
    "scalp": 400,
    "intraday": 400,
    "cipher": 400,
    "swing": 400,
    "elite": 400
}

counts = {k: 0 for k in limits}

# === MAIN ENDPOINT ===
@app.post("/webhook")
async def webhook(req: Request):
    data = await req.json()

    tf = str(data.get("timeframe"))

    # ROUTING
    if tf == "1":
        send("scalp", data)
    
    elif tf == "5":
        send("intraday", data)

    elif tf == "30":
        send("cipher", data)

    elif tf == "240":
        send("swing", data)

    # ELITE FILTER
    if float(data.get("adx", 0)) > 25:
        send("elite", data)

    return {"status": "ok"}

# === SEND FUNCTION ===

def send(channel, data):
    if counts[channel] >= limits[channel]:
        return

    url = WEBHOOKS[channel]
    if not url:
        return

    trade_type = data.get("type", "N/A")
    symbol = data.get("symbol", "N/A")
    adx = float(data.get("adx", 0))

    score = 0

    # ADX (0–40)
    if adx >= 30:
        score += 40
    elif adx >= 25:
        score += 30
    elif adx >= 20:
        score += 20
    else:
        score += 10

    # Trend alignment (0–30)
    if data.get("trend") == trade_type:
        score += 30
    else:
        score += 10

    # HTF alignment (0–20)
    if data.get("htf") == trade_type:
        score += 20

    # Bonus (clean trend)
    if adx > 25:
        score += 10

    # Label
    if score >= 85:
        confidence = "🔥 EXCELLENT"
    elif score >= 75:
        confidence = "🟢 HIGH"
    elif score >= 65:
        confidence = "🟡 GOOD"
    else:
        confidence = "⚪ MEDIUM"

    embed = {
            "embeds": [
                {
                    "title": f"{'🟢 BUY' if trade_type == 'BUY' else '🔴 SELL'} • {symbol} • {format_tf(data.get('timeframe'))}",
                    "color": 3066993 if trade_type == "BUY" else 15158332,

                    "description":
                        f"💰 **Entry**       `{float(data.get('entry',0)):.2f}`\n\n"
                        f"🛑 **Stop Loss**   `{float(data.get('sl',0)):.2f}`\n\n"
                        f"🎯 **TP1**         `{float(data.get('tp1',0)):.2f}`\n\n"
                        f"🚀 **TP2**         `{float(data.get('tp2',0)):.2f}`\n\n"
                        f"🔍 **Confidence**  `{confidence}`",

                    "thumbnail": {
                        "url": get_symbol_icon(symbol)
                    },

                    "footer": {
                        "text": "⚡ Cipher • Liquidity Hunter"
                    },

                    "timestamp": datetime.utcnow().isoformat()
                }
            ]
        }

    payload = {
        "username": f"{symbol} Bot",
        "avatar_url": get_symbol_icon(symbol),
        **embed
    }

    requests.post(url, json=payload)
    counts[channel] += 1

