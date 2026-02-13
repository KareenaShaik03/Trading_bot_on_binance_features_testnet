import logging
from binance.exceptions import BinanceAPIException

class OrderService:
    def __init__(self, client):
        self.client = client

    def place_order(self, symbol, side, order_type, quantity, price=None, stop_price=None):

        try:
            logging.info(f"Placing {order_type} order: {side} {quantity} {symbol}")

            if order_type.upper() == "MARKET":
                order = self.client.futures_create_order(
                    symbol=symbol,
                    side=side.upper(),
                    type="MARKET",
                    quantity=quantity
                )

            elif order_type.upper() == "LIMIT":
                order = self.client.futures_create_order(
                    symbol=symbol,
                    side=side.upper(),
                    type="LIMIT",
                    quantity=quantity,
                    price=price,
                    timeInForce="GTC"
                )
            elif order_type.upper() == "STOP":
                order = self.client.futures_create_order(
                    symbol=symbol,
                    side=side.upper(),
                    type="STOP",
                    quantity=quantity,
                    price=price,
                    stopPrice=stop_price,
                    timeInForce="GTC"
                )

            else:
                raise ValueError("Unsupported order type")

            logging.info(f"Order response: {order}")
            return order

        except BinanceAPIException as e:
            logging.error(f"Binance API error: {e}")
            raise

        except Exception as e:
            logging.error(f"Unexpected error: {e}")
            raise
