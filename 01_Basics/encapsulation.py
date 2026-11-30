class BankAccount:
    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print("Deposit successful")

    def get_balance(self):
        return self.__balance


account = BankAccount("Pavana", 5000)

account.deposit(2000)

print("Account Holder:", account.account_holder)
print("Current Balance:", account.get_balance())
