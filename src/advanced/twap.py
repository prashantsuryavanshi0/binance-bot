import time
from config import client
from logger import logger

def twap(symbol, side, total_qty, parts, delay):
    qty = total_qty / parts

    for i in range(parts):
        try:
            client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=qty
            )
            logger.info(f"TWAP order {i+1} executed")
            time.sleep(delay)
        except Exception as e:
            logger.error(f"TWAP Error: {e}")
