"""Trendline-following via linear regression slope."""
import numpy as np
from engines._base import BaseEngine

class TrendEngine(BaseEngine):
    name = "Trend"

    def analyze(self, symbol, tf, candles):
        if len(candles) < 50: return None
        closes = np.array([c["close"] for c in candles[-50:]])
        x = np.arange(len(closes))
        slope, intercept = np.polyfit(x, closes, 1)
        price = closes[-1]
        trendline = slope * (len(closes)-1) + intercept

        if slope > 0 and price > trendline * 0.999:
            return self._signal(symbol, tf, "BUY", price, candles,
                                f"Up-trend slope={slope:.4f}, price above trendline")
        if slope < 0 and price < trendline * 1.001:
            return self._signal(symbol, tf, "SELL", price, candles,
                                f"Down-trend slope={slope:.4f}, price below trendline")
        return None