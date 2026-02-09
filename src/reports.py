from collections import defaultdict

def category_summary(expenses):
    summary = defaultdict(float)
    for exp in expenses:
        summary[exp.category] += exp.amount

    print("\n📊 Category-wise Summary:")
    for cat, total in summary.items():
        print(f"{cat}: ₹{total}")

def monthly_report(expenses, month):
    total = 0
    for exp in expenses:
        if exp.date.startswith(month):
            total += exp.amount

    print(f"\n📅 Total expenses for {month}: ₹{total}")
