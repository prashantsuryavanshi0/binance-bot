import sys
from config import client
from logger import logger

def place_market_order(symbol, side, quantity):
    try:
        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=quantity
        )
        logger.info(f"Market Order Placed: {order}")
        print("Market Order Successful")
    except Exception as e:
        logger.error(f"Market Order Error: {e}")
        print("Error:", e)

if __name__ == "__main__":
    _, symbol, side, qty = sys.argv
    place_market_order(symbol, side, float(qty))
