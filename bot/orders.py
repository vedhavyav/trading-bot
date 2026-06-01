import os
from typing import Dict, Any, Optional
from bot.client import BinanceFuturesTestnetClient
from bot.validators import validate_symbol, validate_side, validate_order_type, validate_quantity, validate_price
from bot.logging_config import logger
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

def place_binance_order(symbol: str, side: str, order_type: str, quantity: float, price: Optional[float] = None) -> Dict[str, Any]:
    try:
        # Validate inputs
        symbol = validate_symbol(symbol)
        side = validate_side(side)
        order_type = validate_order_type(order_type)
        quantity = validate_quantity(quantity)
        price = validate_price(price, order_type)

        api_key = os.getenv("BINANCE_API_KEY")
        api_secret = os.getenv("BINANCE_API_SECRET")

        if not api_key or not api_secret:
            raise ValueError("BINANCE_API_KEY and BINANCE_API_SECRET must be set in the environment or .env file.")

        client = BinanceFuturesTestnetClient(api_key, api_secret)
        
        response = client.place_order(symbol, side, order_type, quantity, price)
        logger.info(f"Order successfully placed. Order ID: {response.get('orderId')}")
        return response

    except ValueError as ve:
        logger.error(f"Validation Error: {ve}")
        raise
    except Exception as e:
        logger.error(f"Order Placement Error: {e}")
        raise
