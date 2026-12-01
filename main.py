"""CSV-backed personal expense tracker."""
from __future__ import annotations
import csv
from collections import defaultdict
from datetime import date, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA_DIR = ROOT / "data"
CSV_FILE = DATA_DIR / "expenses.csv"
FIELDS = ["id", "date", "amount", "category", "description", "payment_method"]
CATEGORIES = ["Food", "Transport", "Education", "Shopping", "Bills", "Health", "Entertainment", "Other"]

def ensure_store() -> None:
    DATA_DIR.mkdir(exist_ok=True)
    if not CSV_FILE.exists():
        with CSV_FILE.open("w", newline="", encoding="utf-8") as f:
            csv.DictWriter(f, fieldnames=FIELDS).writeheader()

def load_expenses() -> list[dict]:
    ensure_store()
    with CSV_FILE.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def save_expenses(rows: list[dict]) -> None:
    with CSV_FILE.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)

def next_id(rows: list[dict]) -> int:
    return max((int(r["id"]) for r in rows if r.get("id", "").isdigit()), default=0) + 1

def prompt_date() -> str:
    while True:
        value = input(f"Date (YYYY-MM-DD) [today {date.today()}]: ").strip() or str(date.today())
        try:
            return date.fromisoformat(value).isoformat()
        except ValueError:
            print("Use a valid date in YYYY-MM-DD format.")

def add_expense() -> None:
    rows = load_expenses()
    while True:
        try:
            amount = round(float(input("Amount (positive number): ₹").strip()), 2)
            if amount > 0:
                break
        except ValueError:
            pass
        print("Enter an amount greater than zero.")
    print("Categories:", ", ".join(CATEGORIES))
    category = input("Category: ").strip().title()
    if category not in CATEGORIES:
        category = "Other"
    description = input("Description: ").strip() or "—"
    payment = input("Payment method (Cash/UPI/Card/Other): ").strip().title() or "Other"
    row = {"id": str(next_id(rows)), "date": prompt_date(), "amount": f"{amount:.2f}", "category": category, "description": description, "payment_method": payment}
    rows.append(row)
    save_expenses(rows)
    print(f"Saved expense #{row['id']}.")

def show(rows: list[dict]) -> None:
    if not rows:
        print("No expenses found.")
        return
    print("\n" + "-"*88)
    print(f"{'ID':<5}{'DATE':<13}{'AMOUNT':>12}  {'CATEGORY':<17}{'DESCRIPTION':<25}{'PAYMENT':<12}")
    print("-"*88)
    for r in rows:
        print(f"{r['id']:<5}{r['date']:<13}{'₹'+r['amount']:>12}  {r['category']:<17}{r['description'][:23]:<25}{r['payment_method']:<12}")
    print("-"*88)
    print(f"Records: {len(rows)} | Total: ₹{sum(float(r['amount']) for r in rows):,.2f}")

def filter_expenses() -> None:
    rows = load_expenses()
    category = input("Category filter (Enter for all): ").strip().title()
    start = input("From date YYYY-MM-DD (Enter to skip): ").strip()
    end = input("To date YYYY-MM-DD (Enter to skip): ").strip()
    try:
        if start: date.fromisoformat(start)
        if end: date.fromisoformat(end)
    except ValueError:
        print("Invalid date filter.")
        return
    result = [r for r in rows if (not category or r["category"] == category) and (not start or r["date"] >= start) and (not end or r["date"] <= end)]
    show(result)

def summary() -> None:
    rows = load_expenses()
    if not rows:
        print("No data to summarise yet.")
        return
    totals: dict[str, float] = defaultdict(float)
    months: dict[str, float] = defaultdict(float)
    for r in rows:
        totals[r["category"]] += float(r["amount"])
        months[r["date"][:7]] += float(r["amount"])
    print("\nCATEGORY SUMMARY")
    for cat, amount in sorted(totals.items(), key=lambda item: item[1], reverse=True):
        print(f"  {cat:<20} ₹{amount:>10,.2f}")
    print("\nMONTHLY SUMMARY")
    for month, amount in sorted(months.items()):
        print(f"  {month:<12} ₹{amount:>10,.2f}")
    print(f"\nOverall spending: ₹{sum(totals.values()):,.2f}")

def main() -> None:
    ensure_store()
    while True:
        print("\n" + "="*48 + "\n       SMART EXPENSE TRACKER | PROJECT 03\n" + "="*48)
        print("1. Add expense\n2. View all expenses\n3. Filter expenses\n4. Summary statistics\n0. Exit")
        choice = input("Select: ").strip()
        if choice == "1": add_expense()
        elif choice == "2": show(load_expenses())
        elif choice == "3": filter_expenses()
        elif choice == "4": summary()
        elif choice == "0":
            print(f"Your data is stored at: {CSV_FILE}")
            break
        else: print("Invalid option.")

if __name__ == "__main__":
    main()
