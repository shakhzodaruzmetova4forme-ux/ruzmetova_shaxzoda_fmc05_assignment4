
stock = {
    "popcorn": 6,
    "juice": 9,
    "nachos": 5,
    "candy": 8
}


def read_amount(text):
    text = text.strip()

    if not text.isdigit():
        raise ValueError("amount must be a whole number")

    amount = int(text)

    if amount < 1 or amount > 10:
        raise ValueError("amount must be from 1 to 10")

    return amount


def sell(stock, snack, amount):
    available = stock[snack]

    if amount > available:
        raise ValueError(f"only {available} left")

    stock[snack] -= amount


def handle_line(stock, line):
    if line.count(":") != 1:
        raise ValueError("use the format 'snack: amount'")

    snack, amount_text = line.split(":")

    snack = snack.strip().lower()
    amount = read_amount(amount_text)

    sell(stock, snack, amount)

    sale_record = (snack, amount)

    return sale_record


# Main program

sold = {}
accepted = 0
rejected = 0

while True:
    line = input("Enter a sale: ")

    if line.strip().lower() == "done":
        break

    try:
        sale_record = handle_line(stock, line)

        snack, amount = sale_record

        sold[snack] = sold.get(snack, 0) + amount

        accepted += 1

        print(f"{line} -> sold")

    except ValueError as error:
        rejected += 1
        print(f"{line} -> {error}")

    except KeyError as error:
        rejected += 1
        print(f"{line} -> unknown snack {error}")


# Final report

print(f"Accepted sales: {accepted}")
print(f"Rejected sales: {rejected}")

if sold:
    print("Sold:")

    for snack, amount in sold.items():
        print(f"  {snack}: {amount}")

    best_seller = max(sold, key=sold.get)

    print(
        f"Best seller: {best_seller} "
        f"({sold[best_seller]} portions)"
    )

else:
    print("Sold: none")


out_of_stock = [
    snack for snack, amount in stock.items()
    if amount == 0
]

if out_of_stock:
    print(f"Out of stock: {', '.join(out_of_stock)}")
else:
    print("Out of stock: none")
