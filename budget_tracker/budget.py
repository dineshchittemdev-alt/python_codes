import csv
import os

CSV_FILE = "budget.csv"

def ensure_file():
    if not os.path.exists(CSV_FILE):
        with open(CSV_FILE, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["Date", "Category", "Amount", "Notes"])

def add_expense():
    date = input("Date (YYYY-MM-DD): ")
    category = input("Category: ")
    amount = input("Amount: ")
    notes = input("Notes: ")
    with open(CSV_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([date, category, amount, notes])
    print("Expense added.")

def main():
    ensure_file()
    print("Budget Tracker")
    add_expense()

if __name__ == "__main__":
    main()
