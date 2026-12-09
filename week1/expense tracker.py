# expense tracker
def add_expense(expenses):
    description = input("Enter expense: ").strip()
    try:
        amount = float(input("Enter expense amount: "))
        if amount <= 0:
            print("Amount should be greater than zero")
        else:
            expenses.append((description, amount))
            print(f"Added: {description} - {amount:.2f}")
    except ValueError:
        print("Invalid input")
def view_expenses(expenses):
    if not expenses:
        print("No expenses")
        return
    print("\nAll Expenses")
    for desc, amt in expenses:
        print(f"{desc}: ${amt:.2f}")

def view_total(expenses):
    total = sum(amt for _, amt in expenses)
    print(f"\nTotal Spent: {total:.2f}")

def main():
    expenses = []
    while True:
        print("1.Add")
        print("2.view")
        print("3.Total")
        print("4.exit")
        choice = input("Enter(1-4): ").strip()
            
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            view_total(expenses)
        elif choice == "4":
            print("exit")
            break
        else:
            print("Invalid choice")
        

if __name__ == "__main__":
    main()

 