import json
import os

DATA_FILE = "expenses.json"

def load_expenses():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []

def save_expenses(expenses):
    with open(DATA_FILE, "w") as f:
        json.dump(expenses, f, indent=4)

def add_expense(expenses):
    description = input("Enter expense description: ")
    try:
        amount = float(input("Enter amount: "))
    except ValueError:
        print("Invalid amount. Please enter a number.")
        return
    
    category = input("Enter category (e.g., Food, Travel, Rent): ")
    expenses.append({"description": description, "amount": amount, "category": category})
    save_expenses(expenses)
    print("✅ Expense added!")

def view_expenses(expenses):
    if not expenses:
        print("No expenses recorded yet.")
        return
    
    print("\n--- 💰 Your Expenses ---")
    total = 0
    for i, exp in enumerate(expenses, 1):
        print(f"{i}. {exp['description']} - ${exp['amount']} [{exp['category']}]")
        total += exp['amount']
    print(f"------------------------")
    print(f"Total: ${total:.2f}")

def main():
    expenses = load_expenses()
    
    while True:
        print("\n--- 💸 Expense Tracker ---")
        print("1. View Expenses")
        print("2. Add Expense")
        print("3. Exit")
        
        choice = input("Select an option: ")
        
        if choice == '1':
            view_expenses(expenses)
        elif choice == '2':
            add_expense(expenses)
        elif choice == '3':
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
