rates = {
    "USD": 0.012,
    "EUR": 0.011,
    "GBP": 0.009,
    "JPY": 1.74,
    "AED": 0.044
}

print("===== Currency Converter =====")

while True:
    amount = float(input("\nEnter amount in INR: "))
    currency = input("Convert to (USD/EUR/GBP/JPY/AED): ").upper()

    if currency in rates:
        result = amount * rates[currency]
        print(f"\n{amount} INR = {result:.2f} {currency}")
    else:
        print("\nInvalid Currency!")

    choice = input("\nDo another conversion? (yes/no): ").lower()

    if choice != "yes":
        print("\nThank you for using Currency Converter!")
        break