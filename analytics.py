import matplotlib.pyplot as plt
from currency import convert_to_usd


def show_expense_chart(transactions):

    categories = {}

    for t in transactions:

        if t["type"] == "expense":

            category = t["category"]
            amount = convert_to_usd(t["amount"], t["currency"])

            if category in categories:
                categories[category] += amount
            else:
                categories[category] = amount

    if not categories:
        print("No expenses to display.")
        return

    labels = categories.keys()
    values = categories.values()

    plt.pie(values, labels=labels, autopct='%1.1f%%')
    plt.title("Expense Distribution")
    plt.show()