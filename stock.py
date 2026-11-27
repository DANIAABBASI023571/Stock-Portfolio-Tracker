stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "MSFT": 300,
    "GOOGL": 200,
    "AMZN": 220
}

print("Available Stocks:")

for name, price in stocks.items():
    print(name, ":", price)
