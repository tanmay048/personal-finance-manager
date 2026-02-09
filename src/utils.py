from datetime import datetime

def validate_amount(amount):
    try:
        amount = float(amount)
        if amount <= 0:
            raise ValueError
        return amount
    except:
        print("❌ Invalid amount. Please enter a positive number.")
        return None

def validate_date(date_str):
    try:
        datetime.strptime(date_str, "%Y-%m-%d")
        return date_str
    except:
        print("❌ Invalid date format. Use YYYY-MM-DD.")
        return None

def pause():
    input("\nPress Enter to continue...")
