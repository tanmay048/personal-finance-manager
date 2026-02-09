import csv
import os
from expense import Expense

FILE_PATH = "data/expenses.csv"

def load_expenses():
    expenses = []
    if not os.path.exists(FILE_PATH):
        return expenses

    with open(FILE_PATH, 'r') as file:
        reader = csv.reader(file)
        next(reader, None)
        for row in reader:
            if row:
                expenses.append(Expense(row[2], row[1], row[0], row[3]))
    return expenses

def save_expenses(expenses):
    with open(FILE_PATH, 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(["Date", "Category", "Amount", "Description"])
        for exp in expenses:
            writer.writerow(exp.to_list())

def backup_data():
    with open(FILE_PATH, 'r') as original:
        with open("data/expenses_backup.csv", 'w') as backup:
            backup.write(original.read())
    print("✅ Backup created successfully!")
