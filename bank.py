from customer import Customer
from account import Account

class Bank:

    def __init__(self, bank):
        self.bankname = bank
        self.customers = []
        self.accounts = []

    @property
    def bankname(self):
        return self._bankname
    
    @bankname.setter
    def bankname(self, type):
        if not isinstance(type, str) or not type.strip():
            raise ValueError("Invalid Curreny")
        else:
            self._bankname = type

# Customer 
    def register_customer(self, customer_obj):
        if isinstance(customer_obj, Customer):
            self.customers.append(customer_obj)
        if customer_obj in self.accounts:
            raise ValueError("Account already exists!")

    def display_customers(self):
        if self.customers == []:
            return "Here is no customer in the list!"
        else:
            data = []
            for customer in self.customers:
                data.append(customer.customer_info())
            return "\n".join(data)
        
    def search_customer(self, id):
        if self.customers == []:
                    return "Here is no customer in the list!"
        else:
            for customer in self.customers:
                if customer._id == id:
                    return customer.customer_info()
            else:
                raise ValueError("Invalid")

# Account
    def open_account(self, account):
         if not isinstance(account, Account):
            raise ValueError("Invalid account object!")
         if account._account_owner not in self.customers:
            raise ValueError("Customer is not registered!")
         if account in self.accounts:
            raise ValueError("Account already exists!")
         self.accounts.append(account)

    def display_accounts(self):
        if not self.accounts:
            return "Here is no Account in list"
        else:
            data = []
            for account in self.accounts:
                data.append(account.account_info())
            return "\n".join(data)

    def search_account(self, account_number):
        for account in self.accounts:
            if account.account_number == account_number:
                return account.account_info()

    def total_customers(self):
        return len(self.customers)

    def total_accounts(self):
        return len(self.accounts)

        