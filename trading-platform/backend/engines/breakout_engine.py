"""Donchian-style breakout of last N candles."""
from engines._base import BaseEngine

class BreakoutEngine(BaseEngine):
    name = "Breakout"
    LOOKBACK = 20

    def analyze(self, symbol, tf, candles):
        if len(candles) < self.LOOKBACK + 2: return None
        window = candles[-(self.LOOKBACK+1):-1]
        hi = max(c["high"] for c in window)
        lo = min(c["low"]  for c in window)
        last = candles[-1]

        if last["close"] > hi:
            return self._signal(symbol, tf, "BUY", last["close"], candles,
                                f"Breakout above {self.LOOKBACK}-candle high", sl_anchor=lo)
        if last["close"] < lo:
            return self._signal(symbol, tf, "SELL", last["close"], candles,
                                f"Breakdown below {self.LOOKBACK}-candle low", sl_anchor=hi)
        return None