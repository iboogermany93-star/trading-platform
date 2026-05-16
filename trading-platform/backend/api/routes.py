from fastapi import APIRouter, Query
from config import SYMBOLS, TIMEFRAMES, SCHOOLS

def build_router(state):
    r = APIRouter()

    @r.get("/symbols")
    def _symbols(): return SYMBOLS

    @r.get("/timeframes")
    def _timeframes(): return TIMEFRAMES

    @r.get("/schools")
    def _schools(): return SCHOOLS

    @r.get("/prices")
    def _prices():
        return {s: state["data"].latest_price(s) for s in SYMBOLS}

    @r.get("/signals")
    def _signals():
        return [s.model_dump() for s in state["signals"].values()]

    @r.get("/active_trades")
    def _active():
        return [t.model_dump() for t in state["trades"].active.values()]

    @r.get("/closed_trades")
    def _closed():
        return [t.model_dump() for t in state["trades"].closed[-200:]]

    @r.get("/backlist")
    def _backlist(school: str = None, symbol: str = None, timeframe: str = None):
        return [t.model_dump() for t in state["trades"].get_backlist(school, symbol, timeframe)]

    @r.get("/statistics")
    def _stats():
        return [st.model_dump() for st in state["stats"].all()]

    @r.post("/ai/ask")
    def _ask(payload: dict):
        return {"answer": state["ai"].answer(payload.get("question",""), payload.get("lang","en"))}

    @r.post("/ai/generate_trade")
    def _gen(payload: dict):
        return state["ai"].generate_trade(payload.get("symbol","XAUUSD"), payload.get("lang","en"))

    return r