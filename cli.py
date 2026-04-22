import argparse
import logging
import os
import sys

from bot.logging_config import setup_logging
from bot.client import BinanceClient, BinanceAPIError
from bot.validators import (
    validate_symbol, validate_side, validate_order_type,
    validate_quantity, validate_price, ValidationError
)
from bot.orders import (
    place_market_order, place_limit_order, place_stop_market_order,
    print_order_summary, print_order_response
)

setup_logging()
logger = logging.getLogger(__name__)


def get_credentials():
    api_key = os.environ.get("BINANCE_API_KEY", "").strip()
    api_secret = os.environ.get("BINANCE_API_SECRET", "").strip()
    if not api_key:
        api_key = input("Enter API Key   : ").strip()
    if not api_secret:
        api_secret = input("Enter API Secret: ").strip()
    if not api_key or not api_secret:
        print("ERROR: API credentials required.")
        sys.exit(1)
    return api_key, api_secret


def main():
    parser = argparse.ArgumentParser(description="Binance Futures Demo Trading Bot")
    parser.add_argument("--symbol",     required=True)
    parser.add_argument("--side",       required=True)
    parser.add_argument("--type",       required=True, dest="order_type")
    parser.add_argument("--quantity",   required=True)
    parser.add_argument("--price",      default=None)
    parser.add_argument("--stop-price", default=None, dest="stop_price")
    args = parser.parse_args()

    try:
        symbol     = validate_symbol(args.symbol)
        side       = validate_side(args.side)
        order_type = validate_order_type(args.order_type)
        quantity   = validate_quantity(args.quantity)
        price      = validate_price(args.price)      if args.price      else None
        stop_price = validate_price(args.stop_price) if args.stop_price else None

        if order_type == "LIMIT" and price is None:
            raise ValidationError("--price is required for LIMIT orders.")
        if order_type == "STOP_MARKET" and stop_price is None:
            raise ValidationError("--stop-price is required for STOP_MARKET orders.")

    except ValidationError as e:
        print(f"\n❌ Validation Error: {e}\n")
        sys.exit(1)

    params = {"symbol": symbol, "side": side, "type": order_type, "quantity": quantity}
    if price:      params["price"] = price
    if stop_price: params["stopPrice"] = stop_price
    print_order_summary(params)

    api_key, api_secret = get_credentials()
    client = BinanceClient(api_key, api_secret)

    try:
        if order_type == "MARKET":
            response = place_market_order(client, symbol, side, quantity)
        elif order_type == "LIMIT":
            response = place_limit_order(client, symbol, side, quantity, price)
        elif order_type == "STOP_MARKET":
            response = place_stop_market_order(client, symbol, side, quantity, stop_price)

        print_order_response(response)
        logger.info("Success! orderId=%s status=%s", response.get("orderId"), response.get("status"))
        print("\n✅ Order placed successfully!\n")

    except BinanceAPIError as e:
        logger.error("API Error: %s", e)
        print(f"\n❌ Binance API Error: {e}\n")
        sys.exit(1)
    except Exception as e:
        logger.exception("Unexpected error: %s", e)
        print(f"\n❌ Error: {e}\n")
        sys.exit(1)


if __name__ == "__main__":
    main()