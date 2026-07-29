import sys
from expense import ExpenseManager

# --- CONSTANTS --- #
COLOR_RESET = "\033[0m"
COLOR_RED = "\033[91m"
COLOR_GREEN = "\033[92m"
COLOR_YELLOW = "\033[93m"
COLOR_BLUE = "\033[94m"

manager = ExpenseManager()

def print_menu():
    print(f"\n{COLOR_BLUE}=== $ EXPENSE TRACKER ==={COLOR_RESET}")
    print("1. Add an expense")
    print("2. View all expenses")
    print("3. View monthly summary")
    print("4. Delete an expense")
    print("5. Exit")

def add_expense():
    print(f"\n{COLOR_YELLOW}--- Add Expense ---{COLOR_RESET}")
    try:
        amt_str = input("Amount ($): ").strip()
        if not amt_str:
            return
        amt = float(amt_str)
        cat = input("Category (food/transport/bills/etc): ").strip().lower()
        desc = input("Description: ").strip()
        
        if manager.add_expense(amt, cat, desc):
            print(f"{COLOR_GREEN}[+] Expense added successfully!{COLOR_RESET}")
        else:
            print(f"{COLOR_RED}[-] Failed to add expense.{COLOR_RESET}")
    except Exception as e:
        print(f"{COLOR_RED}Error: Invalid input ({e}){COLOR_RESET}")

def view_expenses():
    print(f"\n{COLOR_YELLOW}--- All Expenses ---{COLOR_RESET}")
    expenses = manager.get_all_expenses()
    if not expenses:
        print("No expenses found.")
        return
        
    for e in expenses:
        print(f"[{e['id']}] {e['date']} - {e['category'].upper()}: ${e['amount']} ({e['description']})")

def view_summary():
    print(f"\n{COLOR_YELLOW}--- Summary by Category ---{COLOR_RESET}")
    summary = manager.get_summary()
    if not summary:
        print("No data to summarize.")
        return
        
    total = 0
    for cat, amt in summary.items():
        print(f"{cat.capitalize()}: ${amt:.2f}")
        total += amt
    print(f"{COLOR_GREEN}Total Spent: ${total:.2f}{COLOR_RESET}")

def delete_expense():
    print(f"\n{COLOR_YELLOW}--- Delete Expense ---{COLOR_RESET}")
    exp_id = input("Enter expense ID to delete: ").strip()
    
    if manager.delete_expense(exp_id):
        print(f"{COLOR_GREEN}[+] Expense deleted!{COLOR_RESET}")
    else:
        print(f"{COLOR_RED}[-] Expense not found or could not be deleted.{COLOR_RESET}")

def main():
    while True:
        print_menu()
        choice = input(f"{COLOR_BLUE}Select an option (1-5): {COLOR_RESET}").strip()
        
        if choice == '1':
            add_expense()
        elif choice == '2':
            view_expenses()
        elif choice == '3':
            view_summary()
        elif choice == '4':
            delete_expense()
        elif choice == '5':
            print(f"{COLOR_GREEN}Goodbye!{COLOR_RESET}")
            sys.exit(0)
        else:
            print(f"{COLOR_RED}Invalid choice. Try again.{COLOR_RESET}")

if __name__ == "__main__":
    main()
