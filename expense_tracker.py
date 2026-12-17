import csv
import os
import calendar
from datetime import datetime

FILENAME = "expenses.csv"

SAMPLE_DATA = [
    ("2026-12-01", "Food", 250), ("2026-12-02", "Transport", 60),
    ("2026-12-03", "Food", 180), ("2026-12-04", "Shopping", 1200),
    ("2026-12-05", "Entertainment", 350), ("2026-12-06", "Food", 220),
    ("2026-12-07", "Transport", 80), ("2026-12-08", "Bills", 950),
    ("2026-12-09", "Food", 140), ("2026-12-10", "Health", 400),
    ("2026-12-11", "Transport", 70), ("2026-12-12", "Entertainment", 500),
    ("2026-12-13", "Food", 310), ("2026-12-14", "Shopping", 899),
    ("2026-12-15", "Food", 160), ("2026-12-16", "Transport", 90),
]


def load_expenses():
    expenses = []
    if os.path.exists(FILENAME):
        with open(FILENAME, newline="") as f:
            for row in csv.DictReader(f):
                expenses.append({"date": row["date"],
                                 "category": row["category"],
                                 "amount": float(row["amount"])})
    return expenses


def save_expenses(expenses):
    with open(FILENAME, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["date", "category", "amount"])
        writer.writeheader()
        writer.writerows(expenses)


def add_expense(expenses):
    date = input("Enter date (YYYY-MM-DD): ")
    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        print("Invalid date. Use the format YYYY-MM-DD.")
        return
    category = input("Enter category: ").strip().title()
    try:
        amount = float(input("Enter amount: "))
    except ValueError:
        print("Invalid amount.")
        return
    if amount <= 0:
        print("Amount must be greater than zero.")
        return
    expenses.append({"date": date, "category": category, "amount": amount})
    save_expenses(expenses)
    print("Expense saved.")


def view_expenses(expenses):
    if not expenses:
        print("No expenses yet.")
        return
    print(f"{'Date':<12}{'Category':<15}{'Amount':>8}")
    for e in expenses:
        print(f"{e['date']:<12}{e['category']:<15}{e['amount']:>8.2f}")


def category_totals(expenses):
    totals = {}
    for e in expenses:
        totals[e["category"]] = totals.get(e["category"], 0) + e["amount"]
    return totals


def show_category_totals(expenses):
    totals = category_totals(expenses)
    if not totals:
        print("No expenses yet.")
        return
    for category, total in sorted(totals.items(), key=lambda x: x[1], reverse=True):
        print(f"{category:<15}Rs. {total:.2f}")


def monthly_summary(expenses):
    month = input("Enter month (YYYY-MM): ")
    try:
        first = datetime.strptime(month + "-01", "%Y-%m-%d")
    except ValueError:
        print("Invalid month. Use the format YYYY-MM.")
        return
    month_expenses = [e for e in expenses if e["date"].startswith(month)]
    if not month_expenses:
        print("No expenses found for", month)
        return
    total = sum(e["amount"] for e in month_expenses)
    totals = category_totals(month_expenses)
    highest = max(totals, key=totals.get)
    days = calendar.monthrange(first.year, first.month)[1]
    print("Summary for", month)
    print("Total spent:", f"Rs. {total:.2f}")
    print("Highest category:", highest, f"(Rs. {totals[highest]:.2f})")
    print("Average per day:", f"Rs. {total / days:.2f}", f"({days} days)")


def load_sample_data(expenses):
    added = 0
    for date, category, amount in SAMPLE_DATA:
        e = {"date": date, "category": category, "amount": float(amount)}
        if e not in expenses:
            expenses.append(e)
            added += 1
    save_expenses(expenses)
    print("Added", added, "sample expenses.")


expenses = load_expenses()
print("Loaded", len(expenses), "expenses from", FILENAME)

while True:
    print("\n1. Add  2. View all  3. Totals by category  4. Monthly summary  5. Load sample data  6. Exit")
    choice = input("Enter your choice (1-6): ")

    if choice == "1":
        add_expense(expenses)
    elif choice == "2":
        view_expenses(expenses)
    elif choice == "3":
        show_category_totals(expenses)
    elif choice == "4":
        monthly_summary(expenses)
    elif choice == "5":
        load_sample_data(expenses)
    elif choice == "6":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Please enter a number from 1 to 6.")
