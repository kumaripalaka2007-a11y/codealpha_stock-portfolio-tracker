# Stock Portfolio Tracker

stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "MSFT": 420,
    "AMZN": 190
}

total_investment = 0

while True:
    stock = input("Enter stock name (or 'done' to finish): ").upper()

    if stock == "DONE":
        break

    if stock not in stock_prices:
        print("Stock not found!")
        continue

    quantity = int(input("Enter quantity: "))

    investment = stock_prices[stock] * quantity
    total_investment += investment

    print(f"Value of {stock}: ${investment}")

print("\nTotal Investment Value: $", total_investment)

# Save result to a text file
file = open("portfolio.txt", "w")
file.write("Total Investment Value: $" + str(total_investment))
file.close()

print("Portfolio saved to portfolio.txt")
