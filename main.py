from storage import save_transactions, load_transactions
from analytics import show_expense_chart
from currency import convert_to_usd

transactions = load_transactions()

while True:

    print("\nPersonal Finance Tracker")
    print("1. Add Income")
    print("2. Add Expense")
    print("3. View Transactions")
    print("4. View Balance")
    print("5. Show Expense Chart")
    print("6. Exit")

    choice = input("Choose an option: ")

    if choice == "1":

        try:
            amount = float(input("Enter income amount: "))
            currency = input("Currency (USD/ZWL): ").upper()

            transactions.append({
                "type": "income",
                "amount": amount,
                "currency": currency
            })

            save_transactions(transactions)
            print("Income added.")

        except ValueError:
            print("Invalid amount.")

    elif choice == "2":

        try:
            amount = float(input("Enter expense amount: "))
            currency = input("Currency (USD/ZWL): ").upper()
            category = input("Enter category: ")

            transactions.append({
                "type": "expense",
                "amount": amount,
                "currency": currency,
                "category": category
            })

            save_transactions(transactions)
            print("Expense added.")

        except ValueError:
            print("Invalid amount.")

    elif choice == "3":

        if not transactions:
            print("No transactions yet.")

        for t in transactions:

            if t["type"] == "income":
                print(f"Income: +{t['amount']} {t['currency']}")

            else:
                print(f"Expense: -{t['amount']} {t['currency']} | {t['category']}")

    elif choice == "4":

        balance = 0

        for t in transactions:

            amount_usd = convert_to_usd(t["amount"], t["currency"])

            if t["type"] == "income":
                balance += amount_usd
            else:
                balance -= amount_usd

        print(f"Balance (USD): {round(balance,2)}")

    elif choice == "5":

        show_expense_chart(transactions)

    elif choice == "6":

        print("Goodbye!")
        break

    else:
        print("Invalid choice")