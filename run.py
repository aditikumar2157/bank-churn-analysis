"""Run the churn query on the workbook or six demo rows."""
import argparse
import csv
import sqlite3
from collections import Counter
from pathlib import Path

from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parent


def whole_number(value, minimum):
    return isinstance(value, (int, float)) and value >= minimum and float(value).is_integer()


def load_customers(path):
    workbook = load_workbook(path, read_only=True, data_only=True)
    try:
        rows = workbook["Raw Data"].values
        header = next(rows)
        columns = [header.index(name) for name in (
            "CustomerId", "Geography", "Age", "Balance", "NumOfProducts", "Exited"
        )]
        customers = []
        ids = set()
        for row_number, row in enumerate(rows, start=2):
            key, geography, age, balance, products, exited = (row[i] for i in columns)
            if key is None:
                if any(value is not None for value in (geography, age, balance, products, exited)):
                    raise ValueError("Customer fields present without a customer ID")
                continue
            if (key in ids or not geography or not whole_number(age, 18)
                    or not isinstance(balance, (int, float)) or balance < 0
                    or not whole_number(products, 1) or exited not in (0, 1)):
                raise ValueError(f"Invalid customer record on workbook row {row_number}")
            ids.add(key)
            customers.append((geography, int(age), balance, int(products), int(exited)))
        if not customers:
            raise ValueError("Workbook contains no customer records")
        return customers
    finally:
        workbook.close()


def check_results(customers, results):
    # Count each group in Python so the SQL output has an independent check.
    counts = Counter()
    exits = Counter()
    for geography, age, balance, products, exited in customers:
        if age < 30:
            age_band = "18–29"
        elif age < 45:
            age_band = "30–44"
        elif age < 60:
            age_band = "45–59"
        else:
            age_band = "60+"
        balance_band = "High" if balance >= 100000 else "Medium" if balance >= 50000 else "Low"
        for key in (("Overall", "All customers"), ("Geography", geography),
                    ("Products", str(products)), ("Age", age_band), ("Balance", balance_band),
                    ("Geography and age", f"{geography} / {age_band}")):
            counts[key] += 1
            exits[key] += exited

    expected = {key: (count, exits[key]) for key, count in counts.items()}
    actual = {(dimension, segment): (count, churned)
              for dimension, segment, count, churned, _ in results}
    if expected != actual:
        raise ValueError("SQL segment counts differ from the independent Python tally")
    for _, _, count, churned, rate in results:
        if abs(rate - 100 * churned / count) > 0.00500001:
            raise ValueError("Reported churn percentage exceeds rounding tolerance")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--workbook", type=Path)
    source.add_argument("--demo", action="store_true", help="Use a six-row example dataset")
    parser.add_argument("--output", type=Path, default=Path("segment_results.csv"))
    args = parser.parse_args()
    customers = load_customers(args.workbook) if args.workbook else [
        ("France", 29, 0, 1, 0),
        ("France", 30, 49999, 2, 0),
        ("Germany", 44, 50000, 2, 0),
        ("Germany", 45, 99999, 1, 1),
        ("Spain", 59, 100000, 3, 0),
        ("Spain", 60, 120000, 4, 1),
    ]
    with sqlite3.connect(":memory:") as db:
        db.execute("CREATE TABLE customers (geography TEXT, age INTEGER, balance REAL, products INTEGER, exited INTEGER)")
        db.executemany("INSERT INTO customers VALUES (?, ?, ?, ?, ?)", customers)
        result = db.execute((ROOT / "analysis.sql").read_text(encoding="utf-8"))
        rows = result.fetchall()
        header = [column[0] for column in result.description]
    check_results(customers, rows)
    with args.output.open("w", newline="", encoding="utf-8") as output:
        writer = csv.writer(output)
        writer.writerow(header)
        writer.writerows(rows)
    print(f"Validated {len(customers):,} customers across {len(rows)} reported segments.")


if __name__ == "__main__":
    main()
