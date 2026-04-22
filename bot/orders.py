import logging
from bot.client import BinanceClient

logger = logging.getLogger(__name__)


def place_market_order(client, symbol, side, quantity):
    logger.info("MARKET order | %s %s qty=%s", side, symbol, quantity)
    return client.new_order(symbol=symbol, side=side, type="MARKET", quantity=quantity)


def place_limit_order(client, symbol, side, quantity, price):
    logger.info("LIMIT order | %s %s qty=%s price=%s", side, symbol, quantity, price)
    return client.new_order(
        symbol=symbol, side=side, type="LIMIT",
        quantity=quantity, price=price, timeInForce="GTC"
    )


def place_stop_market_order(client, symbol, side, quantity, stop_price):
    logger.info("STOP_MARKET order | %s %s qty=%s stopPrice=%s", side, symbol, quantity, stop_price)
    return client.new_order(
        symbol=symbol, side=side, type="STOP_MARKET",
        quantity=quantity, stopPrice=stop_price
    )


def print_order_summary(params):
    print("\n" + "=" * 45)
    print("  ORDER REQUEST SUMMARY")
    print("=" * 45)
    for k, v in params.items():
        print(f"  {k:<15}: {v}")
    print("=" * 45)


def print_order_response(r):
    print("\n" + "=" * 45)
    print("  ORDER RESPONSE")
    print("=" * 45)
    for key, label in [
        ("orderId", "Order ID"), ("symbol", "Symbol"),
        ("side", "Side"), ("type", "Type"),
        ("origQty", "Orig Qty"), ("executedQty", "Executed Qty"),
        ("avgPrice", "Avg Price"), ("price", "Limit Price"),
        ("status", "Status"),
    ]:
        if key in r:
            print(f"  {label:<15}: {r[key]}")
    print("=" * 45)