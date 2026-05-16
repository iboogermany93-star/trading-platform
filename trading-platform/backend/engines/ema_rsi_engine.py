"""EMA(50) + RSI(14) classic strategy."""
import numpy as np
from engines._base import BaseEngine

def ema(values, period):
    values = np.asarray(values, dtype=float)
    k = 2/(period+1)
    e = values[0]
    for v in values[1:]:
        e = v*k + e*(1-k)
    return e

def rsi(closes, period=14):
    closes = np.asarray(closes, dtype=float)
    diff = np.diff(closes)
    gains = np.where(diff>0, diff, 0)
    losses = np.where(diff<0, -diff, 0)
    if len(gains) < period: return 50.0
    avg_g = gains[-period:].mean()
    avg_l = losses[-period:].mean() or 1e-9
    rs = avg_g / avg_l
    return 100 - 100/(1+rs)

class EmaRsiEngine(BaseEngine):
    name = "EMA_RSI"

    def analyze(self, symbol, tf, candles):
        if len(candles) < 60: return None
        closes = [c["close"] for c in candles]
        e = ema(closes[-60:], 50)
        r = rsi(closes)
        price = closes[-1]

        if price > e and r < 35:
            return self._signal(symbol, tf, "BUY", price, candles,
                                f"EMA50 uptrend + RSI oversold ({r:.1f})")
        if price < e and r > 65:
            return self._signal(symbol, tf, "SELL", price, candles,
                                f"EMA50 downtrend + RSI overbought ({r:.1f})")
        return None