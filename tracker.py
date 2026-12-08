# Project: Expense Tracker - Installment 6
# Author: Vearne Earluoze R. Rodriguez
# Description: Refactors the expense tracker into modular functions and stores records in a list.

def print_banner():
    """Print the application banner once at startup."""
    print("-" * 40)
    print("\tEXPENSE TRACKER")
    print("\tKnow where your money goes.")
    print("=" * 40)

def print_menu():
    """Print the main menu options."""
    print("=" * 40)
    print("MAIN MENU")
    print("[1] Add an expense")
    print("[2] View all expenses")
    print("[3] Show total spent")
    print("[4] Exit")
    print("=" * 40)

def print_footer(name):
    """Print the closing footer with the user's name."""
    print("-" * 40)
    print(f"Made by: {name} | Installment 6")

def calculate_tax(subtotal, tax_percent):
    """Calculate and return the tax amount."""
    return subtotal * (tax_percent / 100)

def size_message(amount):
    """Return a descriptive size message based on the expense amount."""
    if amount > 200:
        return "  Huge expense — are you sure?"
    elif amount > 100:
        return "  Big expense."
    elif amount > 50:
        return "  Moderate expense."
    else:
        return "  Small expense."

def add_expense(expenses):
    """Prompt for expense details, append the record to expenses, and print its size message."""
    item = input("Item? ")
    amount = float(input("Amount? "))
    category = input("Category? ")
    record = {"item": item, "amount": amount, "category": category}
    expenses.append(record)
    print(size_message(amount))

def show_expenses(expenses):
    """Print all stored expenses in a numbered list."""
    if not expenses:
        print("No expenses yet.")
    else:
        for i, exp in enumerate(expenses, start=1):
            print(f"{i}. {exp['item']} ({exp['category']}):\t${exp['amount']}")

def show_total(expenses, tax_percent, budget):
    """Calculate totals from the expense list and print the summary and budget verdict."""
    subtotal = 0.0
    for exp in expenses:
        subtotal += exp["amount"]
    count = len(expenses)
    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax

    print(f"Expenses:\t{count}")
    print(f"Subtotal:\t${subtotal}")
    print(f"Tax ({tax_percent}%):\t${tax}")
    print(f"Grand total:\t${total}")

    if total > budget:
        over_amount = total - budget
        print(f"Over budget by ${over_amount}!")
    elif total > (0.90 * budget):
        left_amount = budget - total
        print(f"Careful: only ${left_amount} left.")
    else:
        left_amount = budget - total
        print(f"Within budget. ${left_amount} left.")

def main():
    """Run the main expense tracker program."""
    print_banner()
    name = input("What's your name? ")
    tax_percent = float(input("Tax rate %? "))
    budget = float(input("Your budget? "))
    print(f"Welcome, {name}!")

    expenses = []

    while True:
        print_menu()
        choice = input("Choose 1-4: ")

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            show_total(expenses, tax_percent, budget)
        elif choice == "4":
            print(f"Goodbye, {name}!")
            print_footer(name)
            break
        else:
            print("Please choose 1, 2, 3 or 4.")

main()