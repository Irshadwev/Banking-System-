from customer import Customer
from savingaccount import SavingAccount
from currentaccount import CurrentAccount
from bank import Bank

bank = Bank("Meezan")

c1 = Customer(101, "Ali", "+923141599359")
c2 = Customer(102, "Usman", "+923149009473")
c3 = Customer(103, "Akbar", "+923141798890")

bank.register_customer(c1)
bank.register_customer(c2)
bank.register_customer(c3)

print("-" * 50)
print("CUSTOMERS")
print("-" * 50)
print(bank.display_customers())

s1 = SavingAccount(c1, 1001, "PKR", 50000, 5)
s2 = SavingAccount(c2, 1002, "PKR", 25000, 4)

ca1 = CurrentAccount(c3, 2001, "PKR", 30000, 50000)

bank.open_account(s1)
bank.open_account(s2)
bank.open_account(ca1)

print("\n")
print("-" * 50)
print("ACCOUNTS")
print("-" * 50)
print(bank.display_accounts())

print("\n")
print("-" * 50)
print("DEPOSIT")
print("-" * 50)

s1.deposit(5000)
s2.deposit(3000)
ca1.deposit(7000)

print(s1.account_info())
print()
print(s2.account_info())
print()
print(ca1.account_info())

print("\n")
print("-" * 50)
print("WITHDRAW")
print("-" * 50)

s1.withdraw(10000)
s2.withdraw(5000)
ca1.withdraw(40000)

print(s1.account_info())
print()
print(s2.account_info())
print()
print(ca1.account_info())

print("\n")
print("-" * 50)
print("INTEREST")
print("-" * 50)

print(f"{c1.name}: {s1.calculate_interest()}")
print(f"{c2.name}: {s2.calculate_interest()}")

print("\n")
print("-" * 50)
print("SEARCH CUSTOMER")
print("-" * 50)

print(bank.search_customer(102))

print("\n")
print("-" * 50)
print("SEARCH ACCOUNT")
print("-" * 50)

print(bank.search_account(2001))

print("\n")
print("-" * 50)
print("BANK SUMMARY")
print("-" * 50)

print("Total Customers :", bank.total_customers())
print("Total Accounts  :", bank.total_accounts())