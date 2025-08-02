import requests

def convert_currency(amount, from_currency, to_currency):
    url = f"https://api.exchangerate-api.com/v4/latest/{from_currency.upper()}"

    try:
        response = requests.get(url)
        data = response.json()

        if "rates" not in data:
            print("Error: Invalid currency code or API issue.")
            return

        rates = data['rates']

        if to_currency.upper() not in rates:
            print("Target currency not supported.")
            return

        converted_amount = amount * rates[to_currency.upper()]
        print(f"{amount} {from_currency.upper()} = {converted_amount:.2f} {to_currency.upper()}")

    except Exception as e:
        print("Something went wrong:", e)

# User input
amount = float(input("Enter amount: "))
from_currency = input("From currency (e.g., USD): ")
to_currency = input("To currency (e.g., PKR): ")

convert_currency(amount, from_currency, to_currency)