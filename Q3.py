class BankAccount:

    bank_name = "State Bank of India"

    def __init__(self, account_number, holder_name, balance):
        self.account_number = account_number
        self.holder_name = holder_name
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print("Amount Deposited:", amount)

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print("Amount Withdrawn:", amount)
        else:
            print("Insufficient Balance")

    def check_balance(self):
        print("Balance:", self.balance)
        print("Bank:", BankAccount.bank_name)

    @classmethod
    def change_bank_name(cls, new_name):
        cls.bank_name = new_name


a1 = BankAccount(1001, "Rohit", 5000)
a2 = BankAccount(1002, "Ishika", 7000)

a1.deposit(1000)
a1.withdraw(2000)
a1.check_balance()

BankAccount.change_bank_name("Punjab National Bank")

a2.check_balance()