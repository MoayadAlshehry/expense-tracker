import csv
import os
import uuid
from datetime import datetime

DATA_FILE = "expenses.csv"
FIELDNAMES = ["id", "date", "amount", "category", "description"]

class ExpenseManager:
    """Manages reading and writing expenses to a CSV file."""
    
    def __init__(self):
        self.file_path = DATA_FILE
        self._ensure_file_exists()

    def _ensure_file_exists(self):
        if not os.path.exists(self.file_path):
            with open(self.file_path, "w", newline="", encoding="utf-8") as f:
                writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
                writer.writeheader()

    def add_expense(self, amount, category, description):
        try:
            exp_id = str(uuid.uuid4())[:8]
            date_str = datetime.now().strftime("%Y-%m-%d")
            
            with open(self.file_path, "a", newline="", encoding="utf-8") as f:
                writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
                writer.writerow({
                    "id": exp_id,
                    "date": date_str,
                    "amount": amount,
                    "category": category,
                    "description": description
                })
            return True
        except Exception as e:
            print(f"Error adding expense: {e}")
            return False

    def get_all_expenses(self):
        expenses = []
        try:
            with open(self.file_path, "r", newline="", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                for row in reader:
                    expenses.append(row)
        except Exception as e:
            print(f"Error reading expenses: {e}")
        return expenses

    def delete_expense(self, exp_id):
        expenses = self.get_all_expenses()
        new_expenses = [e for e in expenses if e["id"] != exp_id]
        
        if len(expenses) == len(new_expenses):
            return False
            
        try:
            with open(self.file_path, "w", newline="", encoding="utf-8") as f:
                writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
                writer.writeheader()
                writer.writerows(new_expenses)
            return True
        except Exception as e:
            print(f"Error deleting expense: {e}")
            return False
            
    def get_summary(self):
        expenses = self.get_all_expenses()
        summary = {}
        for e in expenses:
            cat = e["category"]
            amt = float(e["amount"])
            if cat in summary:
                summary[cat] += amt
            else:
                summary[cat] = amt
        return summary
