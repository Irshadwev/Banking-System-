# Banking System
 
A simple Python banking system built to practice the four pillars of Object-Oriented Programming.
 
## Features
- Register customers and open Savings or Current accounts
- Deposit, withdraw, and calculate interest
- Search customers/accounts and view bank-wide summaries
## OOP Concepts Used
- **Abstraction** – `Account` is an abstract base class (`ABC`) defining `deposit()`, `withdraw()`, `calculate_interest()`, and `account_info()`
- **Encapsulation** – private attributes with validated `@property` getters/setters (e.g. account balance, contact number)
- **Inheritance** – `SavingAccount` and `CurrentAccount` inherit from `Account`
- **Polymorphism** – each account type implements `withdraw()` and `calculate_interest()` differently (overdraft limit vs. interest rate rules)
## Project Structure
```
├── account.py         # Abstract base class
├── savingaccount.py    # Savings account (interest-earning)
├── currentaccount.py   # Current account (overdraft-enabled)
├── customer.py         # Customer model
├── bank.py             # Manages customers & accounts
├── main.py             # Demo script
└── BankingSystem.drawio # UML class diagram
```
 
## Run
```bash
python main.py
```
 
## Class Diagram
See `BankingSystem` https://drive.google.com/file/d/1_sH9u-qH_xzE35H0YV2yVcjVVLrnkPgJ/view?usp=sharing.