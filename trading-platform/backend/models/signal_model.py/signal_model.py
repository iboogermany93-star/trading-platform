from pydantic import BaseModel
from typing import Literal

class Signal(BaseModel):
    id: str
    school: str
    symbol: str
    timeframe: str
    side: Literal["BUY", "SELL"]
    entry: float
    sl: float
    tp1: float
    tp2: float
    timestamp: str
    reason: str