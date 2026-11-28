
# Smart ATM System
# Beginner-friendly Python assignment

correct_pin = "1234"
balance = 50000.00
transaction_history = []

print("================================")
print("       WELCOME TO SMART ATM     ")
print("================================")

# Login: 3 PIN attempts
attempts = 3
login_success = False

while attempts > 0:
    entered_pin = input("Enter your 4-digit PIN: ")

    if entered_pin == correct_pin:
        print("\nLogin successful!")
        login_success = True
        break
    else:
        attempts -= 1
        print("Incorrect PIN.")

        if attempts > 0:
            print("Attempts remaining:", attempts)
        else:
            print("Your card is blocked due to 3 incorrect attempts.")

# Show ATM menu after successful login
if login_success:

    while True:
        print("\n========== ATM MENU ==========")
        print("1. Check Balance")
        print("2. Withdraw Cash")
        print("3. Deposit Cash")
        print("4. Change PIN")
        print("5. Transaction History")
        print("6. Exit")
        print("=============================")

        choice = input("Choose an option (1-6): ")

        # Option 1: Check balance
        if choice == "1":
            print("Your current balance is: Rs.",
                  format(balance, ".2f"))

        # Option 2: Withdraw cash
        elif choice == "2":
            amount = float(input("Enter amount to withdraw: Rs. "))

            if amount <= 0:
                print("Please enter an amount greater than zero.")

            elif amount > balance:
                print("Insufficient balance.")

            else:
                balance -= amount

                transaction_history.append(
                    "Withdraw: Rs. " + format(amount, ".2f")
                )

                print("Please collect your cash.")
                print("Remaining balance: Rs.",
                      format(balance, ".2f"))

        # Option 3: Deposit cash
        elif choice == "3":
            amount = float(input("Enter amount to deposit: Rs. "))

            if amount <= 0:
                print("Please enter an amount greater than zero.")

            else:
                balance += amount

                transaction_history.append(
                    "Deposit: Rs. " + format(amount, ".2f")
                )

                print("Cash deposited successfully.")
                print("Updated balance: Rs.",
                      format(balance, ".2f"))

        # Option 4: Change PIN
        elif choice == "4":
            old_pin = input("Enter your current PIN: ")

            if old_pin == correct_pin:
                new_pin = input("Enter your new 4-digit PIN: ")

                if len(new_pin) == 4 and new_pin.isdigit():

                    if new_pin != correct_pin:
                        correct_pin = new_pin

                        transaction_history.append("PIN changed")

                        print("PIN changed successfully.")

                    else:
                        print("New PIN must be different from current PIN.")

                else:
                    print("PIN must contain exactly 4 digits.")

            else:
                print("Current PIN is incorrect.")

        # Option 5: Transaction history
        elif choice == "5":
            print("\n===== TRANSACTION HISTORY =====")

            if len(transaction_history) == 0:
                print("No transactions have been made yet.")

            else:
                for transaction in transaction_history:
                    print("-", transaction)

        # Option 6: Exit
        elif choice == "6":
            print("Thank you for using Smart ATM.")
            print("Please take your card.")
            break

        # Invalid menu choice
        else:
            print("Invalid option. Please choose from 1 to 6.")

else:
    print("ATM access denied.")
