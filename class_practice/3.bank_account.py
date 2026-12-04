 # question 3: Create a class named Bank with attributes account_number, account_holder, and balance. Implement methods to display the account details, deposit money, and withdraw money. Create instances of the Bank class and perform operations on them.
    
    
class bank:
    def __init__(self, account_number, account_holder, balance):
        self.account_number = account_number
        self.account_holder = account_holder
        self.balance = balance
        
    def display(self):
        print("Account Number:", self.account_number)
        print("Account Holder:", self.account_holder)
        print("Balance:", self.balance)
        
    def deposit(self, amount):
        self.balance += amount
        print("Deposited:", amount)
        
    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print("Withdrawn:", amount)
        else:
            print("Insufficient balance")
account1 = bank("123456789", "John", 1000)
account1.display()
account1.deposit(500)
account1.withdraw(200)
account1.display()