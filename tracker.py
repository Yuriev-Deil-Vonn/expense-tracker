# Project: Expense Tracker - Installment 7
# Author: Vearne Earluoze R. Rodriguez
# Description: Adds CSV persistence, input sanitization, currency formatting, and error handling.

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
    print(f"Made by: {name} | Installment 7")

def ask_number(prompt):
    """Ask until the user types a number. Return it as a float."""
    while True:
        try:
            return float(input(prompt).strip())
        except ValueError:
            print("Please enter a number, e.g. 4.50")

def load_expenses():
    """Load saved expenses from expenses.csv and return the list."""
    expenses = []
    try:
        with open("expenses.csv", "r") as file:
            for line in file:
                clean_line = line.strip()
                if not clean_line:
                    continue
                parts = clean_line.split(",")
                record = {
                    "item": parts[0],
                    "amount": float(parts[1]),
                    "category": parts[2]
                }
                expenses.append(record)
        print(f"Loaded {len(expenses)} saved expenses.")
    except FileNotFoundError:
        print("No saved expenses yet.")
    return expenses

def save_expenses(expenses):
    """Write all expense records to expenses.csv."""
    with open("expenses.csv", "w") as file:
        for exp in expenses:
            file.write(f"{exp['item']},{exp['amount']},{exp['category']}\n")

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
    """Prompt for expense details, clean inputs, append to list, save to CSV, and print size message."""
    item = input("Item? ").strip().replace(",", "")
    amount = ask_number("Amount? ")
    category = input("Category? ").strip().lower()
    record = {"item": item, "amount": amount, "category": category}
    expenses.append(record)
    save_expenses(expenses)
    print(size_message(amount))

def show_expenses(expenses):
    """Print all stored expenses formatted to two decimal places."""
    if not expenses:
        print("No expenses yet.")
    else:
        for i, exp in enumerate(expenses, start=1):
            print(f"{i}. {exp['item']} ({exp['category']}):\t${exp['amount']:.2f}")

def show_total(expenses, tax_percent, budget):
    """Calculate totals from the expense list and print the summary and budget verdict."""
    subtotal = 0.0
    for exp in expenses:
        subtotal += exp["amount"]
    count = len(expenses)
    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax

    print(f"Expenses:\t{count}")
    print(f"Subtotal:\t${subtotal:.2f}")
    print(f"Tax ({tax_percent}%):\t${tax:.2f}")
    print(f"Grand total:\t${total:.2f}")

    if total > budget:
        over_amount = total - budget
        print(f"Over budget by ${over_amount:.2f}!")
    elif total > (0.90 * budget):
        left_amount = budget - total
        print(f"Careful: only ${left_amount:.2f} left.")
    else:
        left_amount = budget - total
        print(f"Within budget. ${left_amount:.2f} left.")

def main():
    """Run the main expense tracker program."""
    print_banner()
    expenses = load_expenses()
    name = input("What's your name? ").strip().title()
    tax_percent = ask_number("Tax rate %? ")
    budget = ask_number("Your budget? ")
    print(f"Welcome, {name}!")

    while True:
        print_menu()
        choice = input("Choose 1-4: ").strip()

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