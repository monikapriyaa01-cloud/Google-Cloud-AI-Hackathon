print("===== WELCOME TO SMART ATM =====")

balance = 10000
transactions = []

while True:

    print("\n===== ATM MENU =====")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. View Transaction History")
    print("5. Exit")

    choice = int(input("\nEnter your choice: "))

    if choice == 1:

        print("Available Balance: Rs.", balance)

    elif choice == 2:

        amount = float(input("Enter deposit amount: "))

        if amount > 0:
            balance += amount
            transactions.append("Deposited Rs. " + str(amount))
            print("Amount deposited successfully!")
        else:
            print("Invalid deposit amount!")

    elif choice == 3:

        amount = float(input("Enter withdrawal amount: "))

        if amount <= 0:
            print("Enter a valid amount!")

        elif amount > balance:
            print("Insufficient balance!")

        else:
            balance -= amount
            transactions.append("Withdrawn Rs. " + str(amount))
            print("Please collect your money.")

    elif choice == 4:

        print("\n===== TRANSACTION HISTORY =====")

        if len(transactions) == 0:
            print("No transactions available.")
        else:
            for transaction in transactions:
                print(transaction)

    elif choice == 5:

        print("Thank you for using Smart ATM!")
        print("Final Balance: Rs.", balance)
        break

    else:
        print("Invalid choice! Please try again.")
