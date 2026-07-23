from account import Account

class SavingAccount(Account):

    def __init__(self, customer_obj, number, currency, balance, rate):
        super().__init__(customer_obj, number, currency, balance)
        self.interest_rate = rate

    def show_balance(self):
        return self._account_balance

    def deposit(self, amount):
        if not isinstance(amount, int) or amount <= 0:
            raise ValueError("Invalid Amount for deposit!")
        else:
            self._account_balance += amount

    def withdraw(self, amount):
        if not isinstance(amount, int) or amount <= 0 or amount > self._account_balance:
            raise ValueError("Invalid Amount for Withdraw!")
        else:
            self._account_balance -= amount

    def calculate_interest(self):
        interest = 0
        if self._account_balance > 1000:
            interest = self.account_balance * self.interest_rate / 100 
        return interest

    def account_info(self):
        return super().account_info()