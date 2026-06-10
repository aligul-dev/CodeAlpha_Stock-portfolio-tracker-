# Stock Portfolio Tracker made by Ali Gul Tunio
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "AMZN": 130
}

total_investment = 0

print("=== Stock Portfolio Tracker ===")

# Take input from user
while True:

    stock_name = input("Enter stock name (or type 'done' to finish): ").upper()

    if stock_name == "DONE":
        break

    # Check if stock exists
    if stock_name in stock_prices:

        quantity = int(input("Enter quantity: "))

        investment = stock_prices[stock_name] * quantity

        total_investment += investment

        print("Investment in", stock_name, "=", investment)

    else:
        print("Stock not found!")

# Display total investment
print("\nTotal Investment Value =", total_investment)
# Save result in text file
file = open("portfolio.txt", "w")
file.write("Total Investment Value = " + str(total_investment))
file.close()
print("Result saved in portfolio.txt")
