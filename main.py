# atm_machine.py
from atm_handlers import handle_check_balance, handle_deposit, handle_withdraw

def atm_machine():
    pin = "1234"
    balance = 5000

    for attempt in range(3, 0, -1):
        enter_pin = input("Enter the 4-digit pin: ")
        if enter_pin == pin:
            print("\n✅ Login Successful!\n")

            while True:
                print("-----ATM Menu------")
                print("1. Check Balance")
                print("2. Deposit Money")
                print("3. Withdraw Money")
                print("4. Exit")

                choice = input("Enter your choice: ")

                try:
                    if choice == "1":
                        bal = handle_check_balance(balance)
                        print(f"Your balance is: {bal}\n")

                    elif choice == "2":
                        amount = float(input("Enter amount to deposit: "))
                        balance = handle_deposit(balance, amount)
                        print(f"✅ Deposited successfully! New Balance: {balance}\n")

                    elif choice == "3":
                        amount = float(input("Enter amount to withdraw: "))
                        balance = handle_withdraw(balance, amount)
                        print(f"✅ Withdraw successful! Remaining Balance: {balance}\n")

                    elif choice == "4":
                        print("Thank You for using ATM. Goodbye!!")
                        return

                    else:
                        print("Invalid choice. Please try again.\n")

                except ValueError as e:
                    print(f"⚠️ Error: {e}\n")

            break
        else:
            print(f"❌ Incorrect pin! {attempt-1} attempt(s) left.\n")
    else:
        print("🚫 Card Blocked! Too many incorrect attempts.")


if __name__ == "__main__":
    atm_machine()
