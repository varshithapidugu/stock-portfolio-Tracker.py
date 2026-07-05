# Hardcoded dictionary of stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 150,
    "AMZN": 140,
    "MSFT": 320
}

total_investment = 0

print("===== Stock Investment Tracker =====")

# Number of stocks to enter
n = int(input("Enter the number of stocks: "))

for i in range(n):
    stock = input("\nEnter stock name: ").upper()

    if stock in stock_prices:
        quantity = int(input("Enter quantity: "))
        investment = stock_prices[stock] * quantity
        total_investment += investment
        print("Investment for", stock, "=", investment)
    else:
        print("Stock not available!")

print("\nTotal Investment Value =", total_investment)

# Optional: Save result to a text file
file = open("investment.txt", "w")
file.write("Total Investment Value = " + str(total_investment))
file.close()

print("Result saved in investment.txt")

