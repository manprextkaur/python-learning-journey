class BankAccount:
    def __init__(self,owner,balance):
        self.owner=owner
        self.balance=balance
    def deposit(self,amount):
        self.balance+=amount
        print("Deposited:",amount,"New Balance",self.balance)
    def withdraw(self,amount):
        if amount>self.balance:
            print("insufficient balance")
        else:
            self.balance-=amount
            print("Withdrawn:",amount,"New Balance:",self.balance)
class SavingsAccount(BankAccount):
    def __init__(self, owner, balance,interest_rate):
        super().__init__(owner, balance)
        self.interest_rate=interest_rate
    def add_interest(self):
        interest=self.balance*self.interest_rate/100
        self.balance=self.balance+interest
        print("Interest added:",interest,"new balance:",self.balance)
       
account=SavingsAccount("Aman",10000,5)
account.deposit(5000)
account.add_interest()
account.withdraw(30000)
account.withdraw(2000)

