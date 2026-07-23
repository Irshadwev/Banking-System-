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
        if not isinstance(customer_obj, Customer):
            raise ValueError("Invalid customer object!")
        if any(c.id == customer_obj.id for c in self.customers):
            raise ValueError("Customer already registered!")
        self.customers.append(customer_obj)
           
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
                if customer.id == id:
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
         else:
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
        if self.accounts == []:
            return "Here is no Account in the list!"
        else:
            for account in self.accounts:
                if account.account_number == account_number:
                    return account.account_info()
            else:
                raise ValueError("Invalid")

    def total_customers(self):
        return len(self.customers)

    def total_accounts(self):
        return len(self.accounts)

        