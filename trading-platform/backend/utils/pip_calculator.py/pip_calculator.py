from config import PIP_SIZE

def to_pips(price_distance: float, symbol: str) -> float:
    return round(price_distance / PIP_SIZE[symbol], 2)

def from_pips(pips: float, symbol: str) -> float:
    return pips * PIP_SIZE[symbol]