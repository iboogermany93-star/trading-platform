"""Smart Money Concepts: detects order blocks / liquidity sweeps (simplified)."""
from engines._base import BaseEngine

class SMCEngine(BaseEngine):
    name = "SMC"

    def analyze(self, symbol, tf, candles):
        if len(candles) < 50: return None
        recent = candles[-20:]
        highs = [c["high"] for c in recent]
        lows  = [c["low"]  for c in recent]
        last  = candles[-1]
        prev_high = max(highs[:-1])
        prev_low  = min(lows[:-1])

        # Bullish: sweep of liquidity below prev_low then close above it
        if last["low"] < prev_low and last["close"] > prev_low:
            return self._signal(symbol, tf, "BUY", last["close"], candles,
                                "SMC: liquidity sweep below demand zone + bullish reclaim",
                                sl_anchor=last["low"])
        # Bearish: sweep above prev_high then close below
        if last["high"] > prev_high and last["close"] < prev_high:
            return self._signal(symbol, tf, "SELL", last["close"], candles,
                                "SMC: liquidity sweep above supply zone + bearish reclaim",
                                sl_anchor=last["high"])
        return None