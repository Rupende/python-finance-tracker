USD_TO_ZWL = 27.63

def convert_to_usd(amount, currency):

    if currency == "USD":
        return amount

    elif currency == "ZWL":
        return amount / USD_TO_ZWL

    else:
        return amount