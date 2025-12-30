import sys
from config import client
from logger import logger

def place_limit_order(symbol, side, quantity, price):
    try:
        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="LIMIT",
            timeInForce="GTC",
            quantity=quantity,
            price=price
        )
        logger.info(f"Limit Order Placed: {order}")
        print("Limit Order Successful")
    except Exception as e:
        logger.error(f"Limit Order Error: {e}")
        print("Error:", e)

if __name__ == "__main__":
    _, symbol, side, qty, price = sys.argv
    place_limit_order(symbol, side, float(qty), price)
