# Stock Portfolio Tracker

stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 400,
    "AMZN": 190
}

total_investment = 0

print("Welcome to Stock Portfolio Tracker!")

print("\nAvailable Stocks:")
for stock, price in stocks.items():
    print(stock, ":", price)

while True:
    stock_name = input("\nEnter stock name (or done to finish): ").upper()

    if stock_name == "DONE":
        break

    if stock_name in stocks:
        quantity = int(input("Enter quantity: "))
        investment = stocks[stock_name] * quantity
        total_investment += investment
        print("Investment:", investment)
    else:
        print("Stock not available!")

print("\nTotal Investment:", total_investment)
print("Thank you for using Stock Portfolio Tracker!")
        
