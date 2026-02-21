# Python OOP Banking System

A simple Object-Oriented Python project that simulates a basic banking system.  
This project demonstrates inheritance, method overriding, and custom exception handling in a clear and practical way.

![python_label](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![license](https://img.shields.io/badge/License-Open%20Source-green)
![banking_system](https://img.shields.io/badge/Banking%20System-Project-orange)
![object_oriented](https://img.shields.io/badge/Object%20Oriented-Programming-yellow)
![inheritance](https://img.shields.io/badge/Inheritance-Concept-blue)
![custom_exception](https://img.shields.io/badge/Custom%20Exception-Handling-red)
![method_overriding](https://img.shields.io/badge/Method%20Overriding-Feature-purple)
![encapsulation](https://img.shields.io/badge/Encapsulation-Design-green)
![beginner_friendly](https://img.shields.io/badge/Beginner%20Friendly-Yes-brightgreen)
---

## Project Overview

The system provides functionality to:

- Create bank accounts
- Deposit funds
- Withdraw funds
- Transfer money between accounts
- Handle insufficient balance using a custom exception
- Apply interest rewards on deposits
- Add withdrawal fees for savings accounts

---

## Project Structure

### 1. BalanceExceptions
A custom exception class raised when a transaction exceeds the available balance.

### 2. BankAccount
Base class that provides:

- `deposit(amount)`
- `withdraw(amount)`
- `transfer(amount, account)`
- `get_Balance()`
- `viableTransaction(amount)` (internal balance validation)

### 3. InterestRewardsAccount
Inherits from `BankAccount`.

- Overrides `deposit()`
- Adds a 5% reward bonus on each deposit

### 4. SavingsAccount
Inherits from `InterestRewardsAccount`.

- Adds a fixed $5 withdrawal fee
- Overrides withdrawal behavior to include the fee

---

## Inheritance Hierarchy

```
BankAccount
    └── InterestRewardsAccount
            └── SavingsAccount
```

---

## Example Usage

```python
acc1 = BankAccount(1000, "John")
acc2 = SavingsAccount(500, "Emma")

acc1.deposit(200)
acc1.withdraw(100)
acc1.transfer(300, acc2)
```

---

## Exception Handling

If a withdrawal or transfer exceeds the available balance, a custom exception is raised and handled gracefully without terminating the program.

Example output:

```
Withdraw interrupted: Sorry, account John has only balance $100.00
```

---

## Concepts Demonstrated

- Object-Oriented Programming (OOP)
- Inheritance
- Method Overriding
- Encapsulation
- Custom Exceptions
- Structured class design

---

## Requirements

- Python 3.x
- No external dependencies

---

## License

This project is open-source and intended for educational purposes.