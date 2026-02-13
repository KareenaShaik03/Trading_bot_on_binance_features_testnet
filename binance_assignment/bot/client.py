from binance.client import Client

class BinanceClient:
    def __init__(self, api_key, api_secret):
        self.client = Client(api_key, api_secret)
        self.client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"
        self.client.API_URL = "https://testnet.binancefuture.com"

    def get_client(self):
        return self.client
