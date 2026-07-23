from abc import ABC, abstractmethod
from customer import Customer

class Account(ABC):

    def __init__(self, customer_obj, number, currency, balance):
        self.account_owner = customer_obj
        self.account_number = number
        self.account_currency = currency 
        self.account_balance = balance

    @property
    def account_owner(self):
        return self._account_owner
    
    @account_owner.setter
    def account_owner(self, customer_obj):
        if not isinstance(customer_obj, Customer):
            raise ValueError("Invalid Name")
        else:
            self._account_owner = customer_obj

    @property
    def account_number(self):
        return self._account_number 
    
    @account_number.setter
    def account_number(self, amount):
        if not isinstance(amount, int) or amount <= 0:
            raise ValueError("Invalid Number")
        else:
            self._account_number = amount

    @property
    def account_currency(self):
        return self._account_currency
    
    @account_currency.setter
    def account_currency(self, type):
        if not isinstance(type, str) or not type.strip():
            raise ValueError("Invalid Curreny")
        else:
            self._account_currency = type

    @property
    def account_balance(self):
        return self._account_balance 
    
    @account_balance.setter
    def account_balance(self, amount):
        if not isinstance(amount, int) or amount < 0:
            raise ValueError("Invalid Amount")
        else:
            self._account_balance = amount

    @abstractmethod
    def deposit(self):
        pass 

    @abstractmethod
    def withdraw(self):
        pass 

    @abstractmethod
    def calculate_interest(self):
        pass

    @abstractmethod
    def account_info(self):
        return (
                f"Owner: {self._account_owner._name}"
                f"\nAccount Number: {self.account_number}"
                f"\tBalance: {self.account_balance}{self.account_currency}")



