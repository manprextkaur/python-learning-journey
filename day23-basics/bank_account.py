class BankAccount:
    def __init__(self,owner,balance):
        self.owner=owner
        self.balance=balance
    def deposit(self,amount):
        self.balance+=amount
        print("Deposited:",amount,"New Balance",self.balance)
    def withdraw(self,amount):
        if amount>=self.balance:
            print("insufficient balance")
        else:
            self.balance-=amount
            print("Withdrawn:",amount,"New Balance:",self.balance)
account=BankAccount("Aman",10000)
account.deposit(5000)
account.withdraw(30000)
account.withdraw(2000)

