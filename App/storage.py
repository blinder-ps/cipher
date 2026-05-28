from datetime import datetime

class TradeStorage:
    def __init__(self):
        self.reset()

    def reset(self):
        self.date = datetime.utcnow().date()
        self.vip_count = 0
        self.elite_count = 0

    def check_reset(self):
        if datetime.utcnow().date() != self.date:
            self.reset()

    def can_send_vip(self):
        self.check_reset()
        return self.vip_count < 4

    def can_send_elite(self):
        self.check_reset()
        return self.elite_count < 8

    def increment_vip(self):
        self.vip_count += 1

    def increment_elite(self):
        self.elite_count += 1


storage = TradeStorage()