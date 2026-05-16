"""Builds Signal objects with dynamic SL/TP/ATR."""
import uuid
from config import ATR_MULTIPLIER, TP2_RATIO
from utils.atr_calculator import compute_atr
from utils.time_utils import utcnow_iso
from models.signal_model import Signal

def build_signal(school, symbol, tf, side, entry, candles, reason, sl_anchor=None):
    highs = [c["high"] for c in candles]
    lows  = [c["low"]  for c in candles]
    closes= [c["close"] for c in candles]
    atr = compute_atr(highs, lows, closes)
    sl_dist = atr * ATR_MULTIPLIER[tf]

    if side == "BUY":
        sl  = (sl_anchor if sl_anchor else entry - sl_dist)
        risk = entry - sl
        tp1 = entry + risk
        tp2 = entry + risk * TP2_RATIO[tf]
    else:
        sl  = (sl_anchor if sl_anchor else entry + sl_dist)
        risk = sl - entry
        tp1 = entry - risk
        tp2 = entry - risk * TP2_RATIO[tf]

    return Signal(
        id=str(uuid.uuid4()),
        school=school, symbol=symbol, timeframe=tf, side=side,
        entry=round(entry, 4), sl=round(sl, 4),
        tp1=round(tp1, 4), tp2=round(tp2, 4),
        timestamp=utcnow_iso(), reason=reason,
    )