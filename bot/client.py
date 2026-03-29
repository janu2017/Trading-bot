from dotenv import load_dotenv
load_dotenv()

from bot.logging_config import setup_logger
logger = setup_logger()

import time
import hmac
import hashlib
import requests
import os

BASE_URL = os.getenv("BASE_URL")

class BinanceClient:

    def __init__(self):
        self.api_key = os.getenv("BINANCE_API_KEY")
        self.api_secret = os.getenv("BINANCE_API_SECRET")

        if not self.api_key or not self.api_secret:
            raise ValueError("API key or secret not found in environment variables")

    def _sign(self, params):
        query_string = "&".join([f"{k}={v}" for k, v in params.items()])
        return hmac.new(
            self.api_secret.encode(),
            query_string.encode(),
            hashlib.sha256
        ).hexdigest()

    def get_order(self, symbol, order_id):
        endpoint = "/fapi/v1/order"

        params = {
            "symbol": symbol,
            "orderId": order_id,
            "timestamp": int(time.time() * 1000)
        }

        params["signature"] = self._sign(params)

        headers = {
            "X-MBX-APIKEY": self.api_key
        }

        try:
            response = requests.get(
                BASE_URL + endpoint,
                headers=headers,
                params=params
            )

            data = response.json()
            logger.info(f"Fetched order status: {data}")
            return data

        except Exception as e:
            logger.error(f"Error fetching order: {str(e)}")
            return None

    def place_order(self, symbol, side, order_type, quantity, price=None):
        endpoint = "/fapi/v1/order"

        params = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity,
            "timestamp": int(time.time() * 1000)
        }

        if order_type == "LIMIT":
            params["price"] = price
            params["timeInForce"] = "GTC"

        params["signature"] = self._sign(params)

        headers = {
            "X-MBX-APIKEY": self.api_key
        }

        logger.info(f"Placing order: {symbol} {side} {order_type} {quantity} {price}")
        logger.info(f"Request URL: {BASE_URL + endpoint}")
        logger.info(f"Params: {params}")

        try:
            response = requests.post(
                BASE_URL + endpoint,
                headers=headers,
                params=params
            )

            data = response.json()
            logger.info(f"Initial response: {data}")

            # Handle API error
            if "code" in data and data["code"] != 200:
                logger.error(f"API Error: {data}")
                return data

            # Fetch updated order after execution
            if "orderId" in data:
                time.sleep(2)
                updated = self.get_order(symbol, data["orderId"])
                logger.info(f"Updated order: {updated}")
                return updated

            return data

        except Exception as e:
            logger.error(f"Order failed: {str(e)}")
            return None