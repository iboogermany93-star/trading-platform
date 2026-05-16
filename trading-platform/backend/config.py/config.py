# Global platform configuration
SYMBOLS = ["XAUUSD", "XAUEUR", "BTCUSD", "BRENT"]
TIMEFRAMES = ["M5", "M15", "M30", "H1", "H4", "D1"]
SCHOOLS = ["SMC", "PriceAction", "EMA_RSI", "Trend", "Breakout"]

CANDLES_PER_TF = 1000
BACKLIST_LIMIT = 200

PIP_SIZE = {
    "XAUUSD": 0.1,
    "XAUEUR": 0.1,
    "BTCUSD": 1.0,
    "BRENT":  0.01,
}

ATR_MULTIPLIER = {
    "M5": 1.0, "M15": 1.5, "M30": 2.0,
    "H1": 2.5, "H4": 3.0, "D1": 4.0,
}

TP2_RATIO = {
    "M5": 2.0, "M15": 2.5, "M30": 3.0,
    "H1": 3.5, "H4": 4.0, "D1": 5.0,
}

TF_MINUTES = {"M5": 5, "M15": 15, "M30": 30, "H1": 60, "H4": 240, "D1": 1440}