import requests
import pandas as pd
import json
from datetime import datetime

def fetch_coin_data(coin_id, days=7):
    """
    Fetch cryptocurrency market data from CoinGecko API
    """
    try:
        url = f"https://api.coingecko.com/api/v3/coins/{coin_id}/market_chart"
        params = {"vs_currency": "usd", "days": days}
        response = requests.get(url, params=params)

        if response.status_code == 200:
            data = response.json()
            prices = data.get("prices", [])

            df = pd.DataFrame(prices, columns=["Timestamp", "Price"])
            df["Timestamp"] = pd.to_datetime(df["Timestamp"], unit="ms")
            return df
        else:
            print("API Error:", response.status_code)
            return pd.DataFrame()

    except Exception as e:
        print("Error fetching data:", e)
        # Load fallback data
        try:
            with open("data/sample.json", "r") as f:
                fallback_data = json.load(f)
            df = pd.DataFrame(fallback_data, columns=["Timestamp", "Price"])
            df["Timestamp"] = pd.to_datetime(df["Timestamp"])
            return df
        except:
            return pd.DataFrame()
