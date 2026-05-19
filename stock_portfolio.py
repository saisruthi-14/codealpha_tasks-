# Stock Portfolio Tracker

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "AMZN": 130,
    "MSFT": 320
}

# Variable to store total investment value
total_investment = 0

print("📈 Stock Portfolio Tracker")
print("Available Stocks and Prices:")

# Display stock prices
for stock, price in stock_prices.items():
    print(f"{stock} : ${price}")

print()

# Number of different stocks user wants to enter
n = int(input("Enter number of stocks you want to buy: "))

# Loop for user input
for i in range(n):

    stock_name = input("\nEnter stock name: ").upper()

    # Check if stock exists
    if stock_name in stock_prices:

        quantity = int(input("Enter quantity: "))

        investment = stock_prices[stock_name] * quantity
        total_investment += investment

        print(f"Added {quantity} shares of {stock_name}")
        print(f"Investment Value = ${investment}")

    else:
        print("❌ Stock not available!")

# Final output
print("\n📊 Total Investment Value = $", total_investment)

# Optional file saving
choice = input("\nDo you want to save result to a file? (yes/no): ").lower()

if choice == "yes":

    file = open("portfolio.txt", "w")

    file.write("Stock Portfolio Tracker\n")
    file.write(f"Total Investment Value = ${total_investment}")

    file.close()

    print("✅ Result saved to portfolio.txt")

else:
    print("Result not saved.")