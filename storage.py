import csv

def save_transactions(transactions):

    with open("data.csv", "w", newline="") as file:

        writer = csv.writer(file)

        for t in transactions:

            if t["type"] == "income":
                writer.writerow([t["type"], t["amount"], t["currency"], ""])

            else:
                writer.writerow([t["type"], t["amount"], t["currency"], t["category"]])


def load_transactions():

    transactions = []

    try:
        with open("data.csv", "r") as file:

            reader = csv.reader(file)

            for row in reader:

                t_type = row[0]
                amount = float(row[1])
                currency = row[2]
                category = row[3]

                transaction = {
                    "type": t_type,
                    "amount": amount,
                    "currency": currency
                }

                if t_type == "expense":
                    transaction["category"] = category

                transactions.append(transaction)

    except FileNotFoundError:
        pass

    return transactions