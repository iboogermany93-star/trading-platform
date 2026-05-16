from pydantic import BaseModel
from typing import Optional, Literal

class Trade(BaseModel):
    id: str
    school: str
    symbol: str
    timeframe: str
    side: Literal["BUY", "SELL"]
    entry: float
    sl: float
    tp1: float
    tp2: float
    entry_time: str
    exit_time: Optional[str] = None
    exit_price: Optional[float] = None
    result: Optional[Literal["TP1", "TP2", "SL_BEFORE_TP1", "SL_AFTER_TP1", "OPEN"]] = "OPEN"
    rr: Optional[float] = None
    duration_min: Optional[float] = None
    reason: str = ""
    tp1_hit: bool = False