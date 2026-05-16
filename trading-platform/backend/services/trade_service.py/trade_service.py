"""Handles open/active trades, lifecycle, backlist & no-repaint guarantee."""
import uuid
from collections import defaultdict, deque
from datetime import datetime
from config import SYMBOLS, TIMEFRAMES, SCHOOLS, BACKLIST_LIMIT
from models.trade_model import Trade
from utils.time_utils import utcnow_iso

class TradeService:
    def __init__(self):
        self.active = {}
        self.closed = []
        self.backlist = {sc: {s: {tf: deque(maxlen=BACKLIST_LIMIT) for tf in TIMEFRAMES}
                              for s in SYMBOLS} for sc in SCHOOLS}
        self.trial_start = datetime.now()
        self.trial_duration_days = 90
        self.virtual_balance = 10000.0

    def is_trial_active(self) -> bool:
        return datetime.now() < self.trial_start + timedelta(days=self.trial_duration_days)

    def get_trial_info(self) -> dict:
        from datetime import timedelta
        remaining = (self.trial_start + timedelta(days=self.trial_duration_days) - datetime.now()).days
        return {
            "active": self.is_trial_active(),
            "remaining_days": max(0, remaining),
            "virtual_balance": self.virtual_balance,
            "start_date": self.trial_start.isoformat()
        }

    def open_from_signal(self, sig) -> Trade:
        t = Trade(
            id=str(uuid.uuid4()),
            school=sig.school, symbol=sig.symbol, timeframe=sig.timeframe,
            side=sig.side, entry=sig.entry, sl=sig.sl, tp1=sig.tp1, tp2=sig.tp2,
            entry_time=utcnow_iso(), reason=sig.reason,
        )
        self.active[t.id] = t
        return t

    def update_with_price(self, symbol: str, price: float):
        updates = []
        for t in list(self.active.values()):
            if t.symbol != symbol:
                continue
            hit = self._check_levels(t, price)
            if hit:
                updates.append(self._close(t, price, hit))
        return updates

    def _check_levels(self, t: Trade, p: float):
        if t.side == "BUY":
            if p <= t.sl: return "SL_AFTER_TP1" if t.tp1_hit else "SL_BEFORE_TP1"
            if not t.tp1_hit and p >= t.tp1:
                t.tp1_hit = True
            if p >= t.tp2: return "TP2"
        else:
            if p >= t.sl: return "SL_AFTER_TP1" if t.tp1_hit else "SL_BEFORE_TP1"
            if not t.tp1_hit and p <= t.tp1:
                t.tp1_hit = True
            if p <= t.tp2: return "TP2"
        return None

    def _close(self, t: Trade, price: float, result: str) -> Trade:
        t.exit_price = round(price, 4)
        t.exit_time  = utcnow_iso()
        t.result     = result
        risk = abs(t.entry - t.sl) or 1e-9
        reward = abs(price - t.entry)
        t.rr = round(reward / risk, 2) * (1 if result.startswith("TP") else -1)
        from datetime import datetime
        d = (datetime.fromisoformat(t.exit_time) - datetime.fromisoformat(t.entry_time)).total_seconds() / 60
        t.duration_min = round(d, 2)
        self.closed.append(t)
        self.backlist[t.school][t.symbol][t.timeframe].append(t)
        self.active.pop(t.id, None)
        return t

    def get_backlist(self, school=None, symbol=None, tf=None):
        out = []
        schools = [school] if school else SCHOOLS
        symbols = [symbol] if symbol else SYMBOLS
        tfs     = [tf]     if tf     else TIMEFRAMES
        for sc in schools:
            for s in symbols:
                for t in tfs:
                    out.extend(list(self.backlist[sc][s][t]))
        return out