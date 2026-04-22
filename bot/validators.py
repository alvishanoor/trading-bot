VALID_SIDES = {"BUY", "SELL"}
VALID_ORDER_TYPES = {"MARKET", "LIMIT", "STOP_MARKET"}


class ValidationError(Exception):
    pass


def validate_symbol(symbol):
    s = symbol.strip().upper()
    if not s.isalpha() or len(s) < 3:
        raise ValidationError(f"Invalid symbol '{s}'. Example: BTCUSDT")
    return s

def validate_side(side):
    s = side.strip().upper()
    if s not in VALID_SIDES:
        raise ValidationError(f"Invalid side '{s}'. Use BUY or SELL.")
    return s

def validate_order_type(order_type):
    t = order_type.strip().upper()
    if t not in VALID_ORDER_TYPES:
        raise ValidationError(f"Invalid type '{t}'. Use MARKET, LIMIT, or STOP_MARKET.")
    return t

def validate_quantity(quantity):
    try:
        qty = float(quantity)
    except (ValueError, TypeError):
        raise ValidationError(f"Invalid quantity '{quantity}'. Must be a number.")
    if qty <= 0:
        raise ValidationError("Quantity must be greater than 0.")
    return qty

def validate_price(price):
    try:
        p = float(price)
    except (ValueError, TypeError):
        raise ValidationError(f"Invalid price '{price}'. Must be a number.")
    if p <= 0:
        raise ValidationError("Price must be greater than 0.")
    return p