stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 150,
    "MSFT": 420,
    "AMZN": 190
}

def display_available_stocks():
    print("Available Stocks:", ", ".join(stock_prices.keys()))



def check_stock(stock):
    if stock in stock_prices:
        return True
    else:
        return False
    
def get_stock_price(stock):
    return stock_prices[stock]

def calculate_investment(price, quantity):
    return price * quantity

def add_to_portfolio(portfolio, stock, price, quantity, investment):
    portfolio.append(
        (stock, price, quantity, investment)
    )

def calculate_total_investment(portfolio):
    total_investment = 0

    for stock, price, quantity, investment in portfolio:
        total_investment += investment

    return total_investment

def display_portfolio_summary(portfolio, total_investment):

    print("\n----- PORTFOLIO SUMMARY -----")

    if not portfolio:
        print("No stocks were added.")

    else:
        for stock, price, quantity, investment in portfolio:
            print(
                f"{stock} | Price: ${price} | "
                f"Quantity: {quantity} | Value: ${investment}"
            )

        print("-----------------------------")
        print(f"Total Investment: ${total_investment}")

def save_to_file(portfolio, total_investment):

    with open("portfolio.txt", "w") as file:

        file.write("----- STOCK PORTFOLIO -----\n")

        for stock, price, quantity, investment in portfolio:

            file.write(
                f"{stock} | Price: ${price} | "
                f"Quantity: {quantity} | Value: ${investment}\n"
            )

        file.write("---------------------------\n")

        file.write(
            f"Total Investment: ${total_investment}\n"
        )

    print(
        "Portfolio saved successfully to portfolio.txt"
    )

def get_valid_quantity():

    while True:

        try:

            quantity = int(
                input("Enter quantity: ")
            )

            if quantity <= 0:

                print(
                    "Quantity must be greater than 0."
                )

            else:

                return quantity

        except ValueError:

            print(
                "Please enter a valid number."
            )

def get_stock_from_user():

    while True:

        stock = input(
            "\nEnter stock symbol "
            "(or 'done' to finish): "
        ).upper()

        if stock == "DONE":

            return None

        if check_stock(stock):

            return stock

        print(
            "Invalid stock symbol. "
            "Please try again."
        )

def process_stock(portfolio):

    stock = get_stock_from_user()

    if stock is None:

        return False

    quantity = get_valid_quantity()

    price = get_stock_price(stock)

    investment = calculate_investment(
        price,
        quantity
    )

    add_to_portfolio(
        portfolio,
        stock,
        price,
        quantity,
        investment
    )

    print(
        f"{stock}: {quantity} shares "
        f"× ${price} = ${investment}"
    )

    return True

def enter_stocks(portfolio):

    while True:

        result = process_stock(portfolio)

        if result is False:

            break

def ask_save_option(
    portfolio,
    total_investment
):

    if portfolio:

        choice = input(
            "\nDo you want to save the "
            "portfolio? (yes/no): "
        ).lower()

        if choice == "yes":

            save_to_file(
                portfolio,
                total_investment
            )

        else:

            print(
                "Portfolio was not saved."
            )

def display_project_info():

    print(
        "This program calculates the "
        "total value of your stock investments."
    )

    print(
        "Stock prices are predefined "
        "using a Python dictionary."
    )

def run_portfolio_tracker():

    portfolio = []

    total_investment = 0

    print(
        "===== STOCK PORTFOLIO TRACKER ====="
    )

    display_project_info()

    print()

    display_available_stocks()

    enter_stocks(portfolio)

    total_investment = calculate_total_investment(
        portfolio
    )

    display_portfolio_summary(
        portfolio,
        total_investment
    )

    ask_save_option(
        portfolio,
        total_investment
    )

    print(
        "\nThank you for using "
        "Stock Portfolio Tracker!"
    )

def validate_portfolio(portfolio):

    if len(portfolio) == 0:

        return False

    return True

def count_stocks(portfolio):

    count = 0

    for stock in portfolio:

        count += 1

    return count

def calculate_total_shares(portfolio):

    total_shares = 0

    for stock, price, quantity, investment in portfolio:

        total_shares += quantity

    return total_shares



def display_statistics(portfolio):

    if not validate_portfolio(portfolio):

        print(
            "No portfolio statistics available."
        )

        return

    total_stocks = count_stocks(
        portfolio
    )

    total_shares = calculate_total_shares(
        portfolio
    )

    total_value = calculate_total_investment(
        portfolio
    )

    print("\n----- PORTFOLIO STATISTICS -----")
    print(
        f"Number of stocks: {total_stocks}"
    )
    print(
        f"Total shares: {total_shares}"
    )
    print(
        f"Total Investment: ${total_value}"
    )
    print("--------------------------------")

def main():

    portfolio = []

    print(
        "===== STOCK PORTFOLIO TRACKER ====="
    )

    display_available_stocks()

    enter_stocks(portfolio)

    total_investment = calculate_total_investment(
        portfolio
    )

    display_portfolio_summary(
        portfolio,
        total_investment
    )

    if portfolio:

        choice = input(
            "\nDo you want to save the "
            "portfolio? (yes/no): "
        ).lower()

        if choice == "yes":

            save_to_file(
                portfolio,
                total_investment
            )

        else:

            print(
                "Portfolio was not saved."
            )

    print(
        "\nThank you for using "
        "Stock Portfolio Tracker!"
    )

if __name__ == "__main__":

    main()