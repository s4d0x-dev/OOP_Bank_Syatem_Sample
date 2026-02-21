from bank_accounts import *

Ali = BankAccount(100, "Ali")
Sara = BankAccount(400, "Sara")

Ali.get_Balance()
Sara.get_Balance()

Sara.deposit(300)

Ali.withdraw(100)

Sara.transfer(300, Ali)
Ali.get_Balance()

Bahram = InterestRewardsAccount(1000, "Bahram")
Bahram.deposit(100)

Bahram.transfer(100, Ali)

Arash = SavingsAccount(2500, "Arash")
Arash.get_Balance()
Arash.deposit(100)

Arash.transfer(100, Sara)