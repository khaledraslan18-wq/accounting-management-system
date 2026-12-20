
import json
import csv
from datetime import date

FILE_NAME = "transactions.json"


def load_transactions():
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_transactions(transactions):
    with open(FILE_NAME, "w") as file:
        json.dump(transactions, file, indent=4)


def add_transaction():
    transactions = load_transactions()

    transaction_type = input("Type (income/expense): ").lower()

    if transaction_type not in ["income", "expense"]:
        print("Invalid transaction type.")
        return

    description = input("Description: ")
    party = input("Customer/Supplier name: ")

    try:
        amount = float(input("Amount: "))
        if amount <= 0:
            print("Amount must be greater than zero.")
            return
    except ValueError:
        print("Please enter a valid number.")
        return

    transaction = {
        "date": str(date.today()),
        "type": transaction_type,
        "description": description,
        "party": party,
        "amount": amount
    }

    transactions.append(transaction)
    save_transactions(transactions)
    print("Transaction added successfully!")


def show_transactions():
    transactions = load_transactions()

    if not transactions:
        print("No transactions found.")
        return

    for item in transactions:
        print(item)


def financial_report():
    transactions = load_transactions()

    income = sum(
        item["amount"] for item in transactions
        if item["type"] == "income"
    )

    expenses = sum(
        item["amount"] for item in transactions
        if item["type"] == "expense"
    )

    print("\n--- Financial Report ---")
    print("Total Income:", income)
    print("Total Expenses:", expenses)
    print("Net Profit:", income - expenses)


def search_transactions():
    transactions = load_transactions()
    keyword = input("Enter search keyword: ").lower()

    results = [
        item for item in transactions
        if keyword in item.get("description", "").lower()
        or keyword in item.get("party", "").lower()
        or keyword in item.get("type", "").lower()
    ]

    if results:
        for item in results:
            print(item)
    else:
        print("No matching transactions found.")


def export_to_csv():
    transactions = load_transactions()

    if not transactions:
        print("No transactions to export.")
        return

    with open("financial_report.csv", "w", newline="", encoding="utf-8-sig") as file:
        fields = ["date", "type", "description", "party", "amount"]
        writer = csv.DictWriter(file, fieldnames=fields)

        writer.writeheader()

        for item in transactions:
            writer.writerow({
                "date": item.get("date", "N/A"),
                "type": item.get("type", ""),
                "description": item.get("description", ""),
                "party": item.get("party", "N/A"),
                "amount": item.get("amount", 0)
            })

    print("Export completed: financial_report.csv")


def main():
    while True:
        print("\n===== Accounting Management System =====")
        print("1. Add Transaction")
        print("2. Show Transactions")
        print("3. Financial Report")
        print("4. Search Transactions")
        print("5. Export to CSV")
        print("6. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_transaction()
        elif choice == "2":
            show_transactions()
        elif choice == "3":
            financial_report()
        elif choice == "4":
            search_transactions()
        elif choice == "5":
            export_to_csv()
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
