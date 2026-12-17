class Account:
    def __init__(self , balance):
        self._balance = balance
    def deposite(self , amount):
        self._balance+=amount
    def withdrwal(self , amount):
        self._balance  -= amount
    def show_balance(self):
        print("My Balance is " , self._balance)


a1 = Account(2000)

a1.deposite(1478)

a1.show_balance()

a1.withdrwal(2000)


a1.show_balance()

