class Account:
    def __init__(self , balance):
        self.balance = balance
    def deposite(self , amount):
        self.balance += amount

    def withrawl(self , amount):
        self.balance -= amount
    def show_balance(self):
        print(self.balance)

acc = Account(1000)


acc1 = Account(400)

acc2 = Account(2000)


acc.deposite(1000)

acc.withrawl(2000)


acc2.deposite(200)

acc1.withrawl(100)


acc.show_balance()
acc1.show_balance()

acc2.show_balance()