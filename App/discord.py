import requests

def format_message(signal, tag="VIP"):
    direction = "🟢 BUY" if signal.type == "BUY" else "🔴 SELL"

    return f"""
{direction} | {signal.symbol} [{tag}]

⏱ TF: {signal.chart_tf}m
💰 Entry: {signal.entry}
🛑 SL: {signal.sl}

🎯 TP1: {signal.tp1}
🎯 TP2: {signal.tp2}

📊 ADX: {signal.adx}
"""

def send_message(webhook_url, signal, tag="VIP"):
    message = format_message(signal, tag)

    data = {"content": message}

    requests.post(webhook_url, json=data)