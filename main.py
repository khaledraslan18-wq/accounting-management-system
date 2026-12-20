
import json
import os

FILE_NAME = "transactions.json"


def load_transactions():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []


def save_transactions(transactions):
    with open(FILE_NAME, "w") as file:
        json.dump(transactions, file, indent=4)


def add_transaction(transactions):
    print("\n--- Add Transaction ---")

    transaction_type = input(
        "Type (income/expense): "
    ).lower()

    if transaction_type not in ["income", "expense"]:
        print("Invalid transaction type!")
        return

    description = input("Description: ")

    try:
        amount = float(input("Amount: "))
        if amount <= 0:
            print("Amount must be greater than zero!")
            return
    except ValueError:
        print("Please enter a valid amount!")
        return

    transaction = {
        "type": transaction_type,
        "description": description,
        "amount": amount
    }

    transactions.append(transaction)
    save_transactions(transactions)

    print("Transaction added successfully!")


def show_transactions(transactions):
    print("\n--- All Transactions ---")

    if not transactions:
        print("No transactions found.")
        return

    for index, transaction in enumerate(
        transactions, start=1
    ):
        print(
            f"{index}. {transaction['type'].upper()} | "
            f"{transaction['description']} | "
            f"{transaction['amount']:.2f}"
        )


def financial_report(transactions):
    income = sum(
        t["amount"] for t in transactions
        if t["type"] == "income"
    )

    expenses = sum(
        t["amount"] for t in transactions
        if t["type"] == "expense"
    )

    profit = income - expenses

    print("\n--- Financial Report ---")
    print(f"Total Income: {income:.2f}")
    print(f"Total Expenses: {expenses:.2f}")
    print(f"Net Profit: {profit:.2f}")


def main():
    transactions = load_transactions()

    while True:
        print("\n===== ACCOUNTING MANAGEMENT SYSTEM =====")
        print("1. Add Transaction")
        print("2. Show Transactions")
        print("3. Financial Report")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_transaction(transactions)
        elif choice == "2":
            show_transactions(transactions)
        elif choice == "3":
            financial_report(transactions)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again!")


if __name__ == "__main__":
    main()
