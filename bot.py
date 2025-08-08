from binance.client import Client
from binance.enums import *
import logging

class BasicBot:
    def __init__(self, api_key, api_secret, testnet=True):
        self.client = Client(api_key, api_secret)
        if testnet:
            self.client.FUTURES_URL = 'https://testnet.binancefuture.com/fapi'

    def place_order(self, symbol, side, order_type, quantity, price=None):
        try:
            order_params = {
                'symbol': symbol,
                'side': side,
                'type': order_type,
                'quantity': quantity,
            }

            if order_type == ORDER_TYPE_LIMIT:
                order_params['timeInForce'] = TIME_IN_FORCE_GTC
                order_params['price'] = price

            order = self.client.futures_create_order(**order_params)
            logging.info(f"Order placed: {order}")
            return order

        except Exception as e:
            logging.error(f"Error placing order: {e}")
            return None
