import csv
import datetime
import os

# Global list to store expenses
expenses = []
# Global settings
BUDGET_LIMIT = None

def clear_screen():
    """Clears the console screen."""
    os.system('cls' if os.name == 'nt' else 'clear')

def add_expense():
    """Adds a new expense."""
    print("\n--- Add Expense ---")
    description = input("Enter description: ").strip()
    if not description:
        print("Description cannot be empty.")
        return

    try:
        amount = float(input("Enter amount: "))
        if amount <= 0:
            print("Amount must be positive.")
            return
    except ValueError:
        print("Invalid amount. Please enter a number.")
        return

    category = input("Enter category (optional): ").strip()
    
    # Auto-generate date for now, or could ask user
    date_str = datetime.date.today().isoformat()
    
    expense = {
        'description': description,
        'amount': amount,
        'category': category if category else "Uncategorized",
        'date': date_str
    }
    expenses.append(expense)
    print("Expense added successfully!")
    check_budget_warning()

def update_expense():
    """Updates an existing expense."""
    view_expenses()
    if not expenses:
        return

    try:
        index = int(input("\nEnter the number of the expense to update: ")) - 1
        if 0 <= index < len(expenses):
            expense = expenses[index]
            print(f"Updating: {expense['description']} - ${expense['amount']}")
            
            new_desc = input(f"New description ({expense['description']}): ").strip()
            if new_desc:
                expense['description'] = new_desc
            
            new_amount_str = input(f"New amount ({expense['amount']}): ").strip()
            if new_amount_str:
                try:
                    new_amount = float(new_amount_str)
                    if new_amount > 0:
                        expense['amount'] = new_amount
                    else:
                        print("Amount must be positive. Keeping old amount.")
                except ValueError:
                    print("Invalid amount. Keeping old amount.")
            
            new_cat = input(f"New category ({expense['category']}): ").strip()
            if new_cat:
                expense['category'] = new_cat
                
            print("Expense updated successfully!")
            check_budget_warning()
        else:
            print("Invalid expense number.")
    except ValueError:
        print("Invalid input.")

def delete_expense():
    """Deletes an expense."""
    view_expenses()
    if not expenses:
        return

    try:
        index = int(input("\nEnter the number of the expense to delete: ")) - 1
        if 0 <= index < len(expenses):
            removed = expenses.pop(index)
            print(f"Deleted: {removed['description']} - ${removed['amount']}")
            check_budget_warning()
        else:
            print("Invalid expense number.")
    except ValueError:
        print("Invalid input.")

def view_expenses(filter_category=None):
    """Displays all expenses, optionally filtered by category."""
    print("\n--- All Expenses ---")
    if not expenses:
        print("No expenses recorded.")
        return

    filtered_expenses = expenses
    if filter_category:
        filtered_expenses = [e for e in expenses if e['category'].lower() == filter_category.lower()]
        if not filtered_expenses:
            print(f"No expenses found for category: {filter_category}")
            return

    print(f"{'No.':<5} {'Date':<12} {'Description':<20} {'Category':<15} {'Amount':<10}")
    print("-" * 65)
    for i, expense in enumerate(filtered_expenses, 1):
        # If we are filtering, the index might be confusing if we use the original list index vs display index.
        # For simplicity in 'update/delete', we usually want the original index.
        # But here 'i' is just for display count unless we map it back.
        # To keep it simple for update/delete, those functions call view_expenses without filter
        # and ask for absolute index (user creates map mentally). 
        # If filtering, we should probably print the original index if we want to support operations on filtered views,
        # but requirements didn't specify acting on filtered views directly.
        
        # Let's find the actual index in the main list to show, in case this view is used for selection context?
        # Actually update/delete call view_expenses() with no filter, so standard enumeration is fine.
        
        print(f"{i:<5} {expense['date']:<12} {expense['description']:<20} {expense['category']:<15} ${expense['amount']:.2f}")

def expense_summary():
    """Shows total expenses."""
    total = sum(e['amount'] for e in expenses)
    print(f"\nTotal Expenses: ${total:.2f}")

def monthly_summary():
    """Shows expenses for a specific month."""
    try:
        month = int(input("Enter month (1-12): "))
        if not (1 <= month <= 12):
            print("Invalid month.")
            return
        
        current_year = datetime.date.today().year
        monthly_expenses = [e for e in expenses if int(e['date'].split('-')[1]) == month and int(e['date'].split('-')[0]) == current_year]
        
        print(f"\n--- Summary for {datetime.date(current_year, month, 1).strftime('%B %Y')} ---")
        if not monthly_expenses:
            print("No expenses found for this month.")
        else:
            total = sum(e['amount'] for e in monthly_expenses)
            for e in monthly_expenses:
                 print(f"{e['date']}: {e['description']} - ${e['amount']:.2f}")
            print(f"Total: ${total:.2f}")
            
    except ValueError:
        print("Invalid input.")

def filter_by_category_menu():
    """Menu option for filtering."""
    cat = input("Enter category to filter by: ").strip()
    view_expenses(filter_category=cat)

def set_budget():
    """Sets a monthly budget."""
    global BUDGET_LIMIT
    try:
        amount = float(input("Enter monthly budget limit: "))
        if amount > 0:
            BUDGET_LIMIT = amount
            print(f"Budget set to ${BUDGET_LIMIT:.2f}")
            check_budget_warning()
        else:
            print("Budget must be positive.")
    except ValueError:
        print("Invalid input.")

def check_budget_warning():
    """Checks if total expenses exceed the budget."""
    if BUDGET_LIMIT is None:
        return
    
    # Simple check against ALL expenses or current month? 
    # Usually budget is monthly. Let's do current month budget check.
    current_month = datetime.date.today().month
    current_year = datetime.date.today().year
    
    current_month_total = sum(
        e['amount'] for e in expenses 
        if int(e['date'].split('-')[1]) == current_month and int(e['date'].split('-')[0]) == current_year
    )
    
    if current_month_total > BUDGET_LIMIT:
        print(f"\n[WARNING] You have exceeded your monthly budget of ${BUDGET_LIMIT:.2f}! (Current: ${current_month_total:.2f})")
    elif current_month_total > 0.9 * BUDGET_LIMIT:
        print(f"\n[NOTICE] You are approaching your monthly budget. (Current: ${current_month_total:.2f} / Limit: ${BUDGET_LIMIT:.2f})")

def export_to_csv():
    """Exports expenses to a CSV file."""
    filename = input("Enter filename to export (e.g., expenses.csv): ").strip()
    if not filename:
        print("Filename cannot be empty.")
        return
    
    if not filename.endswith('.csv'):
        filename += '.csv'
        
    try:
        with open(filename, 'w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(["Description", "Amount", "Category", "Date"])
            for e in expenses:
                writer.writerow([e['description'], e['amount'], e['category'], e['date']])
        print(f"Expenses exported to {filename} successfully.")
    except Exception as e:
        print(f"Error exporting to CSV: {e}")

def main_menu():
    while True:
        print("\n=== Expense Tracker ===")
        print("1. Add Expense")
        print("2. Update Expense")
        print("3. Delete Expense")
        print("4. View All Expenses")
        print("5. Filter by Category")
        print("6. View Total Summary")
        print("7. View Monthly Summary")
        print("8. Set Monthly Budget")
        print("9. Export to CSV")
        print("0. Exit")
        
        choice = input("Select an option: ").strip()
        
        if choice == '1':
            add_expense()
        elif choice == '2':
            update_expense()
        elif choice == '3':
            delete_expense()
        elif choice == '4':
            view_expenses()
        elif choice == '5':
            filter_by_category_menu()
        elif choice == '6':
            expense_summary()
        elif choice == '7':
            monthly_summary()
        elif choice == '8':
            set_budget()
        elif choice == '9':
            export_to_csv()
        elif choice == '0':
            print("Exiting Expense Tracker. Goodbye!")
            break
        else:
            print("Invalid option. Please try again.")

if __name__ == "__main__":
    try:
        main_menu()
    except KeyboardInterrupt:
        print("\nExiting...")
