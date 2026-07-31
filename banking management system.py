#2.banking management system
class Account:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print("Deposited:", amount)

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print("Withdrawn:", amount)
        else:
            print("Insufficient Balance")

    def show_balance(self):
        print("Current Balance:", self.balance)


name = input("Enter account holder name: ")
balance = float(input("Enter initial balance: "))

acc = Account(name, balance)

while True:
    print("\n1.Deposit  2.Withdraw  3.Balance  4.Exit")
    choice = int(input("Enter choice: "))

    if choice == 1:
        amt = float(input("Enter amount to deposit: "))
        acc.deposit(amt)

    elif choice == 2:
        amt = float(input("Enter amount to withdraw: "))
        acc.withdraw(amt)

    elif choice == 3:
        acc.show_balance()

    elif choice == 4:
        print("Thank you!")
        break

    else:
        print("Invalid choice")