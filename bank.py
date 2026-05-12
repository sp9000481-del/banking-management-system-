import random


class BankAccount:

    def __init__(self, name, account_no):
        self.name = name
        self.account_no = account_no
        self.balance = random.randint(100000, 999999)

    def check_balance(self):
        print("Current Balance:", self.balance)

    def deposit_money(self):
        amount = float(input("Enter amount to deposit: "))

        if amount > 0:
            self.balance += amount
            print("Money deposited successfully!")
            print("New Balance:", self.balance)
        else:
            print("Invalid amount!")

    def withdraw_money(self):
        amount = float(input("Enter amount to withdraw: "))

        if amount <= self.balance:
            self.balance -= amount
            print("Money withdrawn successfully!")
            print("New Balance:", self.balance)
        else:
            print("Insufficient balance!")

    def display_menu(self):

        while True:

            print("\n----- Bank Menu -----")
            print("1. Check Balance")
            print("2. Deposit Money")
            print("3. Withdraw Money")
            print("4. Exit")

            choice = input("Enter your choice (1-4): ")

            if choice == "1":
                self.check_balance()

            elif choice == "2":
                self.deposit_money()

            elif choice == "3":
                self.withdraw_money()

            elif choice == "4":
                print("Thank you for using Bank Account Manager!")
                break

            else:
                print("Invalid choice! Please try again.")


# Main Program

name = input("Enter customer name: ")
account_no = input("Enter your account number: ")

account = BankAccount(name, account_no)

print("\nAccount created successfully!")
print("Welcome,", account.name)

account.display_menu()

with open("bank.txt", "w") as file:
    file.write(f"Customer Name: {account.name}\n")
    file.write(f"Account Number: {account.account_no}\n")
    file.write(f"Final Balance: {account.balance}\n")