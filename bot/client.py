import hmac
import hashlib
import time
import requests
from typing import Dict, Any, Optional
from urllib.parse import urlencode
from bot.logging_config import logger

class BinanceFuturesTestnetClient:
    BASE_URL = "https://testnet.binancefuture.com"

    def __init__(self, api_key: str, api_secret: str):
        self.api_key = api_key
        self.api_secret = api_secret
        if not self.api_key or not self.api_secret:
            logger.error("API Key and Secret must be provided.")
            raise ValueError("API Key and Secret must be provided.")

        # Synchronize time with server to prevent timestamp ahead errors
        self.time_offset = 0
        self._sync_time()

    def _sync_time(self):
        try:
            url = f"{self.BASE_URL}/fapi/v1/time"
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            server_time = response.json()['serverTime']
            local_time = int(time.time() * 1000)
            self.time_offset = server_time - local_time
            logger.debug(f"Time offset synced: {self.time_offset}ms")
        except Exception as e:
            logger.error(f"Failed to sync time: {e}")

    def _generate_signature(self, query_string: str) -> str:
        return hmac.new(
            self.api_secret.encode('utf-8'),
            query_string.encode('utf-8'),
            hashlib.sha256
        ).hexdigest()

    def _get_timestamp(self) -> int:
        return int(time.time() * 1000) + self.time_offset

    def _send_request(self, method: str, endpoint: str, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        if params is None:
            params = {}

        params['timestamp'] = self._get_timestamp()
        
        # Remove any None values from params
        params = {k: v for k, v in params.items() if v is not None}

        query_string = urlencode(params)
        signature = self._generate_signature(query_string)
        params['signature'] = signature

        url = f"{self.BASE_URL}{endpoint}"
        headers = {
            "X-MBX-APIKEY": self.api_key
        }

        logger.debug(f"Sending {method} request to {endpoint} with params: {params}")

        try:
            if method.upper() == "GET":
                response = requests.get(url, headers=headers, params=params, timeout=10)
            elif method.upper() == "POST":
                response = requests.post(url, headers=headers, params=params, timeout=10)
            else:
                raise ValueError(f"Unsupported HTTP method: {method}")

            response.raise_for_status()
            logger.debug(f"Received response: {response.status_code}")
            return response.json()
            
        except requests.exceptions.HTTPError as e:
            logger.error(f"HTTPError: {e} | Response: {response.text}")
            raise Exception(f"Binance API Error: {response.text}")
        except requests.exceptions.RequestException as e:
            logger.error(f"Network Error: {e}")
            raise Exception(f"Network error while communicating with Binance API: {e}")

    def place_order(self, symbol: str, side: str, order_type: str, quantity: float, price: Optional[float] = None) -> Dict[str, Any]:
        endpoint = "/fapi/v1/order"
        params = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity
        }

        if order_type == "LIMIT":
            params["price"] = price
            params["timeInForce"] = "GTC" # Good Till Cancel

        logger.info(f"Placing {order_type} order for {quantity} {symbol} at {side} side. Price: {price}")
        return self._send_request("POST", endpoint, params)
