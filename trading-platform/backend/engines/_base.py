"""Base class shared by all engines."""
from services.signal_service import build_signal

class BaseEngine:
    name = "BASE"

    def analyze(self, symbol: str, tf: str, candles: list):
        """Override in subclasses. Returns Signal or None."""
        raise NotImplementedError

    def _signal(self, symbol, tf, side, entry, candles, reason, sl_anchor=None):
        return build_signal(self.name, symbol, tf, side, entry, candles, reason, sl_anchor)