"""Price Action: engulfing & pin-bar with swing-based SL."""
from engines._base import BaseEngine

class PriceActionEngine(BaseEngine):
    name = "PriceAction"

    def analyze(self, symbol, tf, candles):
        if len(candles) < 10: return None
        c1, c2 = candles[-2], candles[-1]
        swing_low  = min(c["low"] for c in candles[-10:])
        swing_high = max(c["high"] for c in candles[-10:])

        bull_engulf = c2["close"] > c2["open"] and c1["close"] < c1["open"] \
                      and c2["close"] > c1["open"] and c2["open"] < c1["close"]
        bear_engulf = c2["close"] < c2["open"] and c1["close"] > c1["open"] \
                      and c2["close"] < c1["open"] and c2["open"] > c1["close"]

        if bull_engulf:
            return self._signal(symbol, tf, "BUY", c2["close"], candles,
                                "PA: bullish engulfing at swing low", sl_anchor=swing_low)
        if bear_engulf:
            return self._signal(symbol, tf, "SELL", c2["close"], candles,
                                "PA: bearish engulfing at swing high", sl_anchor=swing_high)
        return None