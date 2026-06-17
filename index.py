class UserBankAccount:
    def __init__(self, user_id: str, user_balance: int):
        self.user_id = user_id
        self.__balance = user_balance

    def show_balance(self):
        print(f'balance: {self.__balance}')

account = UserBankAccount('tom', 5000)
account.show_balance()