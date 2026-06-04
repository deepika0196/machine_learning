#OOP Assignment 10: Bank Account Class
class BankAccount:
    def __init__(self, account_number, balance=0):
        self.account_number = account_number
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
        else:
            raise ValueError("Deposit amount must be positive.")
    def withdraw(self, amount):
        if amount > 0:
            if self.balance >= amount:
                self.balance -= amount
            else:
                raise ValueError("Insufficient funds.")
        else:
            raise ValueError("Withdrawal amount must be positive.")
    def get_balance(self):
        return self.balance  

account1 = BankAccount("123456789", 1000)
account2 = BankAccount("987654321", 500)
print(account1)
print(account1.account_number)  
print(account1.get_balance())
account1.deposit(200)
print(account1.get_balance())
account1.withdraw(150)
print(account1.get_balance())

#Inheritance Assignment 
