from config import WEBHOOKS, FILTERS
from storage import storage
from discord import send_message

# -------------------------
# CLASSIFY TIMEFRAME
# -------------------------
def classify_signal(signal):
    tf = str(signal.chart_tf)

    if tf in ["1", "3", "5"]:
        return "scalping"
    elif tf in ["15", "30"]:
        return "intraday"
    elif tf in ["60", "240"]:
        return "swing"
    return "intraday"


# -------------------------
# RISK/REWARD CALCULATION
# -------------------------
def calculate_rr(signal):
    risk = abs(signal.entry - signal.sl)
    reward = abs(signal.tp1 - signal.entry)
    if risk == 0:
        return 0
    return reward / risk


# -------------------------
# FILTERS
# -------------------------
def passes_vip_filter(signal):
    rr = calculate_rr(signal)

    return (
        signal.adx >= FILTERS["min_adx_vip"]
        and rr >= FILTERS["min_rr_vip"]
    )


def passes_elite_filter(signal):
    rr = calculate_rr(signal)

    return (
        signal.adx >= FILTERS["min_adx_elite"]
        and rr >= FILTERS["min_rr_elite"]
    )


# -------------------------
# PROCESS SIGNAL
# -------------------------
def process_signal(signal):
    route = classify_signal(signal)

    # ---------------- VIP ----------------
    if passes_vip_filter(signal) and storage.can_send_vip():
        webhook = WEBHOOKS.get(route)
        if webhook:
            send_message(webhook, signal, tag="VIP")
            storage.increment_vip()

    # ---------------- ELITE ----------------
    if passes_elite_filter(signal) and storage.can_send_elite():
        webhook = WEBHOOKS.get("elite")
        if webhook:
            send_message(webhook, signal, tag="ELITE")
            storage.increment_elite()