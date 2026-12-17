import requests
class BinanceClient:
    def __init__(self):
        self.url ="https://api.binance.com/api/v3/ticker/price?"
        self.crypto_name = ""
    def value_input(self):
        self.crypto_name =(input("Enter cryptocurrency symbol (e.g. BTC, ETH): ")).upper() + "USDT"
        print(self.crypto_name)
    def send_request(self):
        try:
            response = requests.get(self.url + "symbol=" + self.crypto_name).json()
            if "code" in response:
                print("Error: Invalid cryptocurrency symbol.")
            else:
                print(f"Current price for {self.crypto_name}: ${response['price']}")
        except requests.exceptions.ConnectionError:
            print("Error: Network connection problem. Please check your internet connection.")
if __name__ == "__main__":
    client = BinanceClient()
    client.value_input()
    client.send_request()

