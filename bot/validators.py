def validate_symbol(symbol: str) -> str:
    """Checks that the trading symbol is uppercase and contains only letters or numbers."""
    symbol = symbol.upper()
    if not symbol.isalnum():
        raise ValueError(f"Invalid symbol '{symbol}'. Must be alphanumeric (e.g., BTCUSDT).")
    return symbol

def validate_side(side: str) -> str:
    """Checks that the order side is either BUY or SELL."""
    side = side.upper()
    if side not in ["BUY", "SELL"]:
        raise ValueError(f"Invalid side '{side}'. Must be BUY or SELL.")
    return side

def validate_order_type(order_type: str) -> str:
    """Checks whether the order type is supported, including the STOP_MARKET option."""
    order_type = order_type.upper()
    allowed_types = ["MARKET", "LIMIT", "STOP_MARKET"]
    if order_type not in allowed_types:
        raise ValueError(f"Invalid order type '{order_type}'. Allowed: {', '.join(allowed_types)}.")
    return order_type

def validate_quantity(quantity: float) -> float:
    """Checks that the quantity entered is greater than zero."""
    if quantity <= 0:
        raise ValueError(f"Invalid quantity '{quantity}'. Must be greater than 0.")
    return float(quantity)

def validate_price(price: float, order_type: str) -> float:
    """Checks that a valid price is provided when the order type requires it."""
    order_type = order_type.upper()
    if order_type == "LIMIT":
        if price is None or price <= 0:
            raise ValueError(f"A valid positive price is required for LIMIT orders.")
    return float(price) if price is not None else None