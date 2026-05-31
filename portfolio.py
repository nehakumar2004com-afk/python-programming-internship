# Stock Portfolio Tracker

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 330,
    "AMZN": 150
}

total_investment = 0

print("===== STOCK PORTFOLIO TRACKER =====")
print("Available Stocks:")
for stock, price in stock_prices.items():
    print(f"{stock}: ${price}")

# Number of stocks to add
n = int(input("\nHow many different stocks do you own? "))

portfolio = {}

for i in range(n):
    stock_name = input("\nEnter stock symbol: ").upper()

    if stock_name in stock_prices:
        quantity = int(input(f"Enter quantity of {stock_name}: "))
        portfolio[stock_name] = quantity

        investment = stock_prices[stock_name] * quantity
        total_investment += investment

    else:
        print("Stock not found in database!")

print("\n===== PORTFOLIO SUMMARY =====")
for stock, quantity in portfolio.items():
    value = stock_prices[stock] * quantity
    print(f"{stock} - Quantity: {quantity}, Value: ${value}")

print(f"\nTotal Investment Value = ${total_investment}")

# Optional: Save result to a text file
with open("portfolio_report.txt", "w") as file:
    file.write("STOCK PORTFOLIO REPORT\n")
    file.write("----------------------\n")

    for stock, quantity in portfolio.items():
        value = stock_prices[stock] * quantity
        file.write(f"{stock} - Quantity: {quantity}, Value: ${value}\n")

    file.write(f"\nTotal Investment Value = ${total_investment}")

print("\nPortfolio report saved as 'portfolio_report.txt'")