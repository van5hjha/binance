from binance.client import Client
from binance.exceptions import BinanceAPIException

API_KEY = "mErHLi79RuhLS9R0NGkeaEBMvcmr490ueqWgOzIU6VesXRZdJEmMpHQg1wer5vaU"
API_SECRET = "76AfZdrEqYTVaTJ4C2AL7zJmY8B675y27RiTCSXmGSsCslFf68uycL8FMukCOpqx"

client = Client(API_KEY, API_SECRET)
client.FUTURES_URL = 'https://testnet.binancefuture.com/fapi'

try:
    account_info = client.futures_account()
    print("✅ API key is valid. Account info retrieved.")
    print(account_info)
except BinanceAPIException as e:
    print("❌ API Error:", e)
except Exception as e:
    print("❌ General Error:", e)
