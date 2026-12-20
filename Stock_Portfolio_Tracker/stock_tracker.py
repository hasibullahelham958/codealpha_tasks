portfolio = {}

def add_stock():
    while True:
        symbol = input("Enter stock name (e.g., AAPL): ").strip().upper()

        if symbol:
            break
        else:
            print("Stock name cannot be empty.")

    while True:
        try:
            quantity = int(input("Enter quantity: "))
            if quantity <= 0:
                print("Quantity must be greater than zero.")
                continue
            break
        except ValueError:
            print("Please enter a valid whole number.")

    while True:
        try:
            purchase_price = float(input("Enter purchase price per share: "))
            if purchase_price <= 0:
                print("Price must be greater than zero.")
                continue
            break
        except ValueError:
            print("Please enter a valid number.")

    while True:
        try:
            current_price = float(input("Enter current price per share: "))
            if current_price < 0:
                print("Price cannot be negative.")
                continue
            break
        except ValueError:
            print("Please enter a valid number.")

    portfolio[symbol] = {
        "quantity": quantity,
        "purchase_price": purchase_price,
        "current_price": current_price
    }

    print(f"{symbol} added successfully!")


def view_portfolio():
    if not portfolio:
        print("Your portfolio is empty.")
        return

    total_investment = 0
    current_value = 0

    print("\n========== YOUR PORTFOLIO ==========")

    for symbol, details in portfolio.items():
        quantity = details["quantity"]
        purchase = details["purchase_price"]
        current = details["current_price"]

        investment = quantity * purchase
        value = quantity * current
        profit_loss = value - investment

        total_investment += investment
        current_value += value

        print(f"\nStock: {symbol}")
        print(f"Quantity: {quantity}")
        print(f"Investment: ${investment:.2f}")
        print(f"Current Value: ${value:.2f}")
        print(f"Profit/Loss: ${profit_loss:.2f}")

    print("\n========== SUMMARY ==========")
    print(f"Total Investment: ${total_investment:.2f}")
    print(f"Current Portfolio Value: ${current_value:.2f}")
    print(f"Total Profit/Loss: ${current_value - total_investment:.2f}")


def main():
    while True:
        print("\n===== STOCK PORTFOLIO TRACKER =====")
        print("1. Add Stock")
        print("2. View Portfolio")
        print("3. Exit")

        choice = input("Choose an option (1-3): ")

        if choice == "1":
            add_stock()
        elif choice == "2":
            view_portfolio()
        elif choice == "3":
            print("Thank you for using Stock Portfolio Tracker!")
            break
        else:
            print("Invalid choice. Please try again.")


main()
