print("CLI FILE STARTED")

import argparse
import os
import logging
from bot.client import BinanceClient
from bot.orders import OrderService
from bot.validators import validate_side, validate_order_type, validate_limit_price
from bot.logging_config import setup_logging

def main():
    setup_logging()

    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--quantity", required=True, type=float)
    parser.add_argument("--price", type=float)
    parser.add_argument("--stop_price", type=float)

    args = parser.parse_args()

    try:
        validate_side(args.side)
        validate_order_type(args.type)
        validate_limit_price(args.type, args.price)

        api_key = os.getenv("BINANCE_API_KEY")
        api_secret = os.getenv("BINANCE_API_SECRET")

        client = BinanceClient(api_key, api_secret).get_client()
        order_service = OrderService(client)

        order = order_service.place_order(
            symbol=args.symbol,
            side=args.side,
            order_type=args.type,
            quantity=args.quantity,
            price=args.price,
            stop_price=args.stop_price
        )

        print("\n✅ Order Request Summary")
        print("------------------------")
        print(f"Symbol: {args.symbol}")
        print(f"Side: {args.side}")
        print(f"Type: {args.type}")
        print(f"Quantity: {args.quantity}")
        if args.type == "STOP" and args.stop_price is None:
            raise ValueError("STOP order requires --stop_price")

        print("\n📦 Order Response")
        print("------------------------")
        print(f"Order ID: {order.get('orderId')}")
        print(f"Status: {order.get('status')}")
        print(f"Executed Qty: {order.get('executedQty')}")
        print(f"Avg Price: {order.get('avgPrice')}")

        print("\n🎉 Order placed successfully!")

    except Exception as e:
        print(f"\n❌ Failed to place order: {str(e)}")

if __name__ == "__main__":
    main()
