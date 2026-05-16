import numpy as np

def compute_atr(highs, lows, closes, period: int = 14) -> float:
    """Standard ATR (Wilder). Returns last ATR value."""
    highs, lows, closes = np.asarray(highs), np.asarray(lows), np.asarray(closes)
    tr = np.maximum(highs[1:] - lows[1:],
                    np.maximum(np.abs(highs[1:] - closes[:-1]),
                               np.abs(lows[1:] - closes[:-1])))
    if len(tr) < period:
        return float(np.mean(tr)) if len(tr) else 0.0
    atr = np.mean(tr[:period])
    for x in tr[period:]:
        atr = (atr * (period - 1) + x) / period
    return float(atr)