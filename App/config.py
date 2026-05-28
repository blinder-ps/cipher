import os
from datetime import time

WEBHOOKS = {
    "scalping": os.getenv("DISCORD_WEBHOOK_SCALPING"),
    "intraday": os.getenv("DISCORD_WEBHOOK_INTRADAY"),
    "swing": os.getenv("DISCORD_WEBHOOK_SWING"),
    "elite": os.getenv("DISCORD_WEBHOOK_ELITE"),
    "closed": os.getenv("DISCORD_WEBHOOK_CLOSED"),
}

# DAILY LIMITS
LIMITS = {
    "vip": 4,
    "elite": 8
}

# FILTER SETTINGS
FILTERS = {
    "min_adx_vip": 25,
    "min_adx_elite": 20,

    "min_rr_vip": 1.5,
    "min_rr_elite": 1.2
}