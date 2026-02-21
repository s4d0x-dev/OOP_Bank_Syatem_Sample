class BalanceExceptions(Exception):
    pass

class BankAccount:
    def __init__(self, initAmount, accName):
        self.Balance = initAmount
        self.Name = accName
        print(f"\nAccount: '{self.Name}' Created.\nBalance = ${self.Balance:.2f}")
    
    def get_Balance(self):
        print(f"\nAccount '{self.Name}' balance = ${self.Balance:.2f}")

    def deposit(self, amount):
        self.Balance = self.Balance + amount
        print("\nDeposit completed.")
        self.get_Balance()

    def viableTransaction(self, amount):
        if self.Balance >= amount:
            return
        else:
            raise BalanceExceptions(
                f"\nSorry, account {self.Name} has only balance ${self.Balance:.2f}"
            )
    def withdraw(self, amount):
        try:
            self.viableTransaction(amount=amount)
            self.Balance = self.Balance - amount
            print(f"\nWithdraw completed.")
            self.get_Balance()
        except BalanceExceptions as error:
            print(f"\nWithdraw interrupted: {error}")
    
    def transfer(self, amount, account):
        try:
            print(f"\n*************\n\nBeginning Transfer...")
            self.viableTransaction(amount)
            self.withdraw(amount)
            account.deposit(amount)
            print("\nTransfer complete! ✔" \
            "\n\n*************")
        except BalanceExceptions as error:
            print(f"\nTransfer Interrupted! X {error}")

class InterestRewardsAccount(BankAccount):
    def deposit(self, amount):
        self.Balance = self.Balance + (amount * 1.05)
        print("\nDeposit Complete.")
        self.get_Balance()

class SavingsAccount(InterestRewardsAccount):
    def __init__(self, initAmount, accName):
        super().__init__(initAmount, accName)
        self.fee = 5
    
    def withdraw(self, amount):
        try:
            self.viableTransaction(amount + self.fee)
            self.Balance = self.Balance - (amount + self.fee)
            print("\nWithdraw Complete!")
            self.get_Balance()
        except BalanceExceptions as error:
            print(f"\nWithdraw Interrupted {error}")