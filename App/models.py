from pydantic import BaseModel

class Signal(BaseModel):
    type: str
    symbol: str
    chart_tf: str
    entry: float
    sl: float
    tp1: float
    tp2: float
    adx: float
    time: str