print("""
==================================================
               H O A   T R A D E S
                  TRADE GUARDIAN
==================================================
       Trade Smart. Manage Risk. Stay Disciplined.
==================================================
""")

names = ["idris", "joe", "doe"]

user_input = input("Enter your name: ").lower()

if user_input in names:
    print("Authorized Welcome")
else:
    print("Access denied")
    exit()

trading_experience = int(input("How many years of experience do you have?: "))

if trading_experience < 1:
    print("Beginner Trader")
elif trading_experience >= 1 and trading_experience <= 3:
    print("Intermediate Trader.")
else:
    print("Experienced Trader.")
    
    
total_risk = 0  #keep track of  accumulated risk 
remaining_risk = 0 #keep track  of draw_down left for the day
trade_history = [] #keep track of trade trader enter

while True:
    print("""
    1. Enter a trade
    2. View trade history
    3. Check remaining daily risk
    4. View profit and loss
    5. Exit
    """)

    choice = int(input("Select an option: "))

    if choice == 1:
        print("Enter a trade")
        instrument = input("please enter a instrument: ").upper()
        direction = input("plese enter a direction: ").lower()
        risk_amount = float(input("please enter a risk"))
        
        if risk_amount > 250 or risk_amount <= 0:
            print("Trade rejected: Invalid risk amount")
            continue
        elif total_risk + risk_amount > 500:
            print("Trade rejected daily limit exit ")
        else:
            total_risk += risk_amount
            print("Trade risk approved")
            trade = {
        "instrument": instrument,
        "direction": direction,
        "risk_amount": risk_amount
        }
    
        trade_history.append(trade)
    elif choice == 2:
        print("View trade history")
        if len(trade_history) == 0:
            print("No trades recorded yet.")
        for trade in trade_history:
            print(f"Instrument: {trade['instrument']}")
            print(f"direction: {trade['direction']}")
            print(f"risk_amount: {trade['risk_amount']:.2f}")
            print("-" * 35)
    elif choice == 3:
        print("Check remaining daily risk")
        remaining_risk = 500 - total_risk
        print(f'You have ${remaining_risk:.2f} for the day ')
        
    elif choice == 4:
        print("View profit and loss")
    elif choice == 5:
        print("Thank you for using HOATRADES")
        break
    else:
        print("Invalid option")