#!/usr/bin/env python3
"""
Expense Tracker - simple CSV summary
CSV format (header): Date,Category,Amount,Description
Example row: 2025-10-01,Food,7.50,Coffee
"""

import csv
from collections import defaultdict
import sys

def parse_amount(s):
    try:
        return float(s)
    except ValueError:
        # remove common currency symbols and commas then try again
        cleaned = s.replace('£','').replace('$','').replace(',','').strip()
        return float(cleaned)

def summarize(csv_path):
    totals = defaultdict(float)
    overall = 0.0
    rows = 0
    with open(csv_path, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for r in reader:
            rows += 1
            amt = parse_amount(r.get('Amount','0') or 0)
            cat = (r.get('Category') or 'Uncategorized').strip()
            totals[cat] += amt
            overall += amt

    print(f"Processed {rows} rows from {csv_path}\n")
    print("Totals by category:")
    for cat, amt in sorted(totals.items(), key=lambda x: -x[1]):
        print(f"  {cat}: £{amt:.2f}")
    print("\nOverall total: £{:.2f}".format(overall))

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python expense_tracker.py sample_expenses.csv")
        sys.exit(1)
    summarize(sys.argv[1])
