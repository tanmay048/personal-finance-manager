from expense import Expense
from file_manager import load_expenses, save_expenses, backup_data
from utils import validate_amount, validate_date, pause
from reports import category_summary, monthly_report

def show_menu():
    print("\n" + "="*40)
    print("     PERSONAL FINANCE MANAGER")
    print("="*40)
    print("1. Add New Expense")
    print("2. View All Expenses")
    print("3. Category-wise Summary")
    print("4. Monthly Report")
    print("5. Backup Data")
    print("6. Exit")

def add_expense(expenses):
    amount = None
    while amount is None:
        amount = validate_amount(input("Enter amount: "))

    category = input("Enter category: ")
    
    date = None
    while date is None:
        date = validate_date(input("Enter date (YYYY-MM-DD): "))

    description = input("Enter description: ")

    expenses.append(Expense(amount, category, date, description))
    save_expenses(expenses)
    print("✅ Expense added successfully!")

def view_expenses(expenses):
    if not expenses:
        print("No expenses found.")
        return
    for exp in expenses:
        print(exp)

def main():
    expenses = load_expenses()

    while True:
        show_menu()
        choice = input("Enter choice (1-6): ")

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            category_summary(expenses)
        elif choice == "4":
            month = input("Enter month (YYYY-MM): ")
            monthly_report(expenses, month)
        elif choice == "5":
            backup_data()
        elif choice == "6":
            print("👋 Exiting. Goodbye!")
            break
        else:
            print("❌ Invalid choice.")

        pause()

if __name__ == "__main__":
    main()
