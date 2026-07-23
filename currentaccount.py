from account import Account

class CurrentAccount(Account):

    def __init__(self, customer_obj, number, currency, balance, limit):
        super().__init__(customer_obj, number, currency, balance)
        self.overdraft_limit = limit
  
    def show_balance(self):
        return self._account_balance

    def deposit(self, amount):
        if not isinstance(amount, int) or amount <= 0:
            raise ValueError("Invalid Amount for deposit!")
        else:
            self._account_balance += amount

    def withdraw(self, amount):
        if not isinstance(amount, int) or amount <= 0 or amount > self.overdraft_limit:
            raise ValueError("Amount is out of withdraw limit!")
        else:
            self._account_balance -= amount

    def calculate_interest(self):
        pass

    def account_info(self): 
        return (
                f"Owner: {self._account_owner._name}"
                f"\nAccount Number: {self.account_number}"
                f"\tBalance: {self.account_balance}{self.account_currency}")