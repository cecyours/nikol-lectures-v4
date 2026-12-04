class BankAccount:
    def __init__(self, balance):
        self.__balance = balance
    def deposit(self, amount):
        self.__balance += amount
    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
        else:
            print("Insufficient balance")
    def show_balance(self):
        print("Balance:", self.__balance)
# Creating object
account = BankAccount(1000)
account.deposit(500)
account.withdraw(200)
account.show_balance()


