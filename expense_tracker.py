expenses = []

while True:
    print("\n1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expense")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        item = input("Enter item: ")
        amount = float(input("Enter amount: "))
        expenses.append((item, amount))
        print("Expense added!")

    elif choice == "2":
        print("\nYour Expenses:")
        for item, amount in expenses:
            print(item, "-", amount)

    elif choice == "3":
        total = sum(amount for item, amount in expenses)
        print("Total Expense:", total)

    elif choice == "4":
        break

    else:
        print("Invalid choice!")