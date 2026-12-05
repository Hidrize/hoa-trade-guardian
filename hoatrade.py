def login(names):
    while True:
        username = input("Enter your username to log in or sign up: ").strip().lower()

        if username:
            break  # Continue once the user enters a username.

        print("Please enter a username.")

    if username in names:
        print(f"Welcome back, {username}!")
    else:
        names.append(username)  # Register the new username.
        print(f"Account created. Welcome, {username}!")


def trader_experience():
    trading_experience = int(input("How many years of experience do you have?: "))

    if trading_experience < 1:
        print("Beginner Trader")
    elif 1 <= trading_experience <= 3:
        print("Intermediate Trader.")
    else:
        print("Experienced Trader.")


def view_trade_history(trade_history):
    print("View trade history")

    if len(trade_history) == 0:
        print("No trades recorded yet.")

    for trade in trade_history:
        print(f"Instrument: {trade['instrument']}")
        print(f"Direction: {trade['direction']}")
        print(f"Risk amount: {trade['risk_amount']:.2f}")
        print(f"Profit/Loss: {trade['profit_loss']:.2f}")
        print("-" * 35)


def check_remaining_risk(total_risk):
    print("Check remaining daily risk")

    remaining_risk = 500 - total_risk
    print(f"You have ${remaining_risk:.2f} for the day")


def view_profit_loss(total_profit_loss):
    print("View profit and loss")
    print(f"Total profit/loss: ${total_profit_loss:.2f}")


def enter_trade(total_risk, total_profit_loss, trade_history):
    print("Enter a trade")

    valid_instruments = {
        "MNQ": "Micro Nasdaq",
        "NQ": "Nasdaq",
        "GC": "Gold",
        "SI": "Silver",
    }

    for symbol, instrument_name in valid_instruments.items():
        print(f"{symbol} - {instrument_name}")

    while True:
        instrument = input("Please enter an instrument: ").strip().upper()

        if instrument in valid_instruments:
            print("Valid instrument")
            break

        print("Invalid instrument")

    direction = input("Please enter a direction: ").lower()

    while True:
        try:
            risk_amount = float(input("Please enter a risk amount: $"))
        except ValueError:
            print("Invalid input. Please enter a valid number for risk amount.")
            continue

        break

    if risk_amount > 250 or risk_amount <= 0:
        print("Trade rejected: Invalid risk amount")
        return total_risk, total_profit_loss

    if total_risk + risk_amount > 500:
        print("Trade rejected: Daily risk limit exceeded")
        return total_risk, total_profit_loss

    while True:
        try:
            profit_loss = float(input("Enter your profit or loss for the trade: $"))
        except ValueError:
            print("Invalid input. Please enter a valid number for profit/loss.")
            continue

        break

    total_risk += risk_amount
    total_profit_loss += profit_loss

    trade = {
        "instrument": instrument,
        "direction": direction,
        "risk_amount": risk_amount,
        "profit_loss": profit_loss,
    }
    trade_history.append(trade)

    print("Trade risk approved")
    return total_risk, total_profit_loss


def main():
    print("""
==================================================
               H O A   T R A D E S
                  TRADE GUARDIAN
==================================================
       Trade Smart. Manage Risk. Stay Disciplined.
==================================================
""")

    names = []  # Store usernames for this run.
    total_risk = 0
    trade_history = []
    total_profit_loss = 0

    login(names)  # The first input prompt after the welcome banner.
    trader_experience()

    while True:
        print("""
        1. Enter a trade
        2. View trade history
        3. Check remaining daily risk
        4. View profit and loss
        5. Exit
        """)

        try:
            choice = int(input("Select an option: "))
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue

        if choice == 1:
            total_risk, total_profit_loss = enter_trade(
                total_risk, total_profit_loss, trade_history
            )
        elif choice == 2:
            view_trade_history(trade_history)
        elif choice == 3:
            check_remaining_risk(total_risk)
        elif choice == 4:
            view_profit_loss(total_profit_loss)
        elif choice == 5:
            print("Thank you for using HOATRADES")
            break
        else:
            print("Invalid option")


if __name__ == "__main__":
    main()