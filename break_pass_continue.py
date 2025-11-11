print("Welcome to DEL - Daily Expense Logger")
Expenses = []

while True:
    print("\n1. Add Expense")
    print("2. View Total")
    print("3. View All Expenses")
    print("4. Future Feature (Not Implemented)")
    print("5. Exit")

    choice = input("Enter your choice: ")

    # If menu input is not a number → skip
    if not choice.isdigit():
        print("Invalid input! Enter a number.")
        continue    

    choice = int(choice)

    if choice == 1:
        amount = input("Enter your Expense: ")

        # If amount is invalid → skip
        if not amount.replace('.', '', 1).isdigit():
            print("Invalid amount! Try again.")
            continue     

        amount = float(amount)
        Expenses.append(amount)  # Add expense to list
        print(f"Expense Added: {amount} taka")

    elif choice == 2:
        print(f"Your Total Expenses: {sum(Expenses)} taka")  # Show total

    elif choice == 3:
        print("Your All Expenses:")
        print(Expenses)  # Show all expenses

    elif choice == 4:
        print("This feature is coming soon!")
        pass   # Placeholder for future feature

    elif choice == 5:
        print("Exiting The App. Thank you!")
        break   # exit the loop → close program

    else:
        print("Invalid choice! Try again.")
        continue   # restart menu
