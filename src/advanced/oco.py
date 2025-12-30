from config import client
from logger import logger

def place_oco(symbol, quantity, take_profit, stop_loss):
    try:
        client.futures_create_order(
            symbol=symbol,
            side="SELL",
            type="TAKE_PROFIT_MARKET",
            stopPrice=take_profit,
            closePosition=True
        )

        client.futures_create_order(
            symbol=symbol,
            side="SELL",
            type="STOP_MARKET",
            stopPrice=stop_loss,
            closePosition=True
        )

        logger.info("OCO Orders Placed")
        print("OCO Setup Done")
    except Exception as e:
        logger.error(f"OCO Error: {e}")
