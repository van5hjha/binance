from bot import BasicBot
import pandas as pd

def get_user_input():
    print("=== Binance Futures Trading Bot ===")
    symbol = input("Enter trading pair (e.g., BTCUSDT): ").upper()
    side = input("Buy or Sell? ").upper()
    order_type = input("Order Type (MARKET/LIMIT): ").upper()
    quantity = float(input("Quantity: "))

    price = None
    if order_type == "LIMIT":
        price = float(input("Price: "))

    return symbol, side, order_type, quantity, price

if __name__ == "__main__":
    from config import API_KEY, API_SECRET
    bot = BasicBot(API_KEY, API_SECRET)


    try:
        symbol, side, order_type, quantity, price = get_user_input()
        response = bot.place_order(symbol, side, order_type, quantity, price)

        if response:
            # Convert the dictionary response to a single-row DataFrame
            df = pd.DataFrame([response])
            print("✅ Order placed successfully:\n", df.head())
        else:
            print("❌ Failed to place order. Check logs.")

    except Exception as e:
        print("❌ Error during order placement:", e)
