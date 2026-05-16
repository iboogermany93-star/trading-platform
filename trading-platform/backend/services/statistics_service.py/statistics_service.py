"""Compute statistics per (school, symbol, timeframe). Updates on each close."""
from collections import Counter
from datetime import datetime
from config import SYMBOLS, TIMEFRAMES, SCHOOLS
from utils.time_utils import session_of
from models.statistics_model import Statistics

class StatisticsService:
    def __init__(self, trade_service):
        self.ts = trade_service

    def compute(self, school, symbol, tf) -> Statistics:
        trades = list(self.ts.backlist[school][symbol][tf])
        st = Statistics(school=school, symbol=symbol, timeframe=tf)
        if not trades:
            return st
        wins = [t for t in trades if t.result in ("TP1", "TP2")]
        losses = [t for t in trades if t.result and t.result.startswith("SL")]
        st.total_trades = len(trades)
        st.wins = len(wins)
        st.losses = len(losses)
        st.tp1_hits = sum(1 for t in trades if t.tp1_hit)
        st.tp2_hits = sum(1 for t in trades if t.result == "TP2")
        st.sl_before_tp1 = sum(1 for t in trades if t.result == "SL_BEFORE_TP1")
        st.sl_after_tp1  = sum(1 for t in trades if t.result == "SL_AFTER_TP1")
        st.win_rate = round(st.wins / st.total_trades * 100, 2)
        gross_profit = sum(abs(t.rr or 0) for t in wins)
        gross_loss   = sum(abs(t.rr or 0) for t in losses) or 1e-9
        st.profit_factor = round(gross_profit / gross_loss, 2)
        st.avg_rr = round(sum(t.rr or 0 for t in trades) / len(trades), 2)

        sessions, hours, days = Counter(), Counter(), Counter()
        for t in wins:
            try:
                dt = datetime.fromisoformat(t.entry_time)
                sessions[session_of(dt)] += 1
                hours[dt.hour] += 1
                days[dt.strftime("%A")] += 1
            except Exception:
                pass
        st.best_session = sessions.most_common(1)[0][0] if sessions else ""
        st.best_hour    = hours.most_common(1)[0][0] if hours else -1
        st.best_day     = days.most_common(1)[0][0] if days else ""
        return st

    def all(self):
        return [self.compute(sc, s, tf)
                for sc in SCHOOLS for s in SYMBOLS for tf in TIMEFRAMES]