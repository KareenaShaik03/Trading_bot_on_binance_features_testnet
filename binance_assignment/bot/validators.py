def validate_side(side):
    if side not in ["BUY", "SELL"]:
        raise ValueError("Side must be BUY or SELL")


def validate_order_type(order_type):
    if order_type not in ["MARKET", "LIMIT",'STOP']:
        raise ValueError("Order type must be MARKET, LIMIT OR STOP")


def validate_limit_price(order_type, price):
    if order_type == ["LIMIT",'STOP'] and price is None:
        raise ValueError(f"{order_type} order requires price")
