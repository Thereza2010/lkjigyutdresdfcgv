class BankAccount:
    def __init__(self, owner_name, account_number, balance=0):
        self.owner_name = owner_name
        self.account_number = account_number
        self.balance = balance

    def show_balance(self):
        print(f"Баланс рахунку {self.account_number}: {self.balance} грн")


class Bank:
    def deposit(self, account, amount):
        account.balance += amount
        print(f"Рахунок поповнено на {amount} грн")

    def withdraw(self, account, amount):
        if amount > account.balance:
            print("Недостатньо коштів")
        else:
            account.balance -= amount
            print(f"Знято {amount} грн")

    def transfer(self, sender, receiver, amount):
        if amount > sender.balance:
            print("Недостатньо коштів для переказу")
        else:
            sender.balance -= amount
            receiver.balance += amount
            print(
                f"Переказано {amount} грн з рахунку "
                f"{sender.account_number} на рахунок {receiver.account_number}"
            )

account1 = BankAccount("Олег", "UA123456", 1000)
account2 = BankAccount("Марія", "UA654321", 500)
bank = Bank()
account1.show_balance()
account2.show_balance()
bank.deposit(account1, 300)
bank.withdraw(account2, 100)
bank.transfer(account1, account2, 400)
account1.show_balance()
account2.show_balance()
