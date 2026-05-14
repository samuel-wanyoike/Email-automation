"""
Leads Loader
============
Function to load leads from CSV file.
"""

import csv

from config import CONFIG


def load_leads(csv_path: str) -> list[dict]:
    leads = []
    with open(csv_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row.get("email"):  # Only leads with emails
                leads.append(row)
    return leads