def calculate_investment(price, quantity):

    total = price * quantity

    return total


def display_investment(name, price, quantity, total):

    print("\n----- STOCK DETAILS -----")

    print("Stock Name:", name)
    print("Stock Price:", price)
    print("Quantity:", quantity)
    print("Total Investment:", total)
