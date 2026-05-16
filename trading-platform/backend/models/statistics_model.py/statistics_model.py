from pydantic import BaseModel

class Statistics(BaseModel):
    school: str
    symbol: str
    timeframe: str
    total_trades: int = 0
    wins: int = 0
    losses: int = 0
    tp1_hits: int = 0
    tp2_hits: int = 0
    sl_before_tp1: int = 0
    sl_after_tp1: int = 0
    win_rate: float = 0.0
    profit_factor: float = 0.0
    avg_rr: float = 0.0
    best_session: str = ""
    best_hour: int = -1
    best_day: str = ""