import requests
import time

COINS = {
    "Bitcoin": "bitcoin",
    "Ethereum": "ethereum",
    "Solana": "solana",
    "Dogecoin": "dogecoin",
    "Ripple (XRP)": "ripple",
    "Litecoin": "litecoin"
}

def get_crypto_data(coin_id, days=7):
    """
    Fetch market chart data for a given coin with rate limiting and retry.
    """
    url = f"https://api.coingecko.com/api/v3/coins/{coin_id}/market_chart"
    params = {"vs_currency": "usd", "days": days}

    try:
        time.sleep(1.5)  # prevent hitting API limit
        response = requests.get(url, params=params)
        response.raise_for_status()
        data = response.json()
        return data.get("prices", [])
    except requests.exceptions.HTTPError as http_err:
        if response.status_code == 429:
            print("⚠ Rate limit hit. Waiting 10s before retrying...")
            time.sleep(10)
            return get_crypto_data(coin_id, days)
        print(f"Error fetching data for {coin_id}: {http_err}")
        return []
    except requests.exceptions.RequestException as e:
        print(f"Error fetching data for {coin_id}: {e}")
        return []
