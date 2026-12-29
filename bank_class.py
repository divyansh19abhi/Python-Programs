class BankAccount:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
        else:
            print("Insufficient balance")

    def display(self):
        print("Name:", self.name)
        print("Balance:", self.balance)

b = BankAccount("Rahul", 5000)

b.deposit(1000)
b.withdraw(2000)
b.display()