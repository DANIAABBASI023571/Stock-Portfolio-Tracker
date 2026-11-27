
# Stock Portfolio Tracker

from stock import stocks
from portfolio import calculate_investment, display_investment

total_investment = 0

print("================================")
print("     STOCK PORTFOLIO TRACKER")
print("================================")

while True:

    name = input("\nEnter Stock Name (or DONE to finish): ").upper()

    if name == "DONE":
        break

    if name in stocks:

        quantity = int(input("Enter Stock Quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than zero!")
            continue

        price = stocks[name]

        investment = calculate_investment(price, quantity)

        total_investment = total_investment + investment

        display_investment(name, price, quantity, investment)

    else:
        print("Stock not found! Please try again.")

print("\n================================")
print("       PORTFOLIO SUMMARY")
print("================================")

print("Total Investment:", total_investment)

# Saving result in text file

with open("portfolio.txt", "w") as file:

    file.write("STOCK PORTFOLIO REPORT\n")
    file.write("======================\n")
    file.write("Total Investment: " + str(total_investment))

print("\nYour report has been saved successfully!")
