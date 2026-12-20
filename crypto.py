import requests
class BinanceClient:
    def __init__(self):
        self.url ="https://api.binance.com/api/v3/ticker/price?"
    def send_request(self,crypto_name):
        crypto_name = crypto_name.upper()
        try:
            response = requests.get(self.url + "symbol=" + crypto_name + "USDT").json()
            if "code" in response:
                return "Error: Invalid cryptocurrency symbol"
            else:
                return f"Current price for {crypto_name}: ${response['price']}"
        except requests.exceptions.ConnectionError:
            return "Error: Network connection problem. Please check your internet connection."
if __name__ == "__main__":
    client = BinanceClient()
    while True:
        coin = input("If you want to stop,write 'exit'; Enter cryptocurrency symbol:")
        if coin.lower() == "exit":
            break
        else:
            print(client.send_request(coin))

