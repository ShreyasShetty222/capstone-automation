class BankAccount:
    def __init__(self, account_number, account_holder, balance=0.0):
        self.account_number = account_number
        self.account_holder = account_holder
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposited ₹{amount}. New balance: ₹{self.balance}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if 0 < amount <= self.balance:
            self.balance -= amount
            print(f"Withdrawn ₹{amount}. Remaining balance: ₹{self.balance}")
        else:
            print("Invalid or insufficient funds.")

    def display(self):
        print(f"Account: {self.account_number}, Holder: {self.account_holder}, Balance: ₹{self.balance}")


class SavingsAccount(BankAccount):
    def __init__(self, account_number, account_holder, balance=0.0, interest_rate=5.0):
        super().__init__(account_number, account_holder, balance)
        self.interest_rate = interest_rate

    def add_interest(self):
        interest = (self.balance * self.interest_rate) / 100
        self.balance += interest
        print(f"Interest added: ₹{interest}. New balance: ₹{self.balance}")


# --- Testing the classes ---
if __name__ == "__main__":
    acc1 = BankAccount("B1001", "John Doe", 10000)
    acc1.display()
    acc1.deposit(2500)
    acc1.withdraw(4000)

    print("\n--- Savings Account ---")
    sav1 = SavingsAccount("S2001", "Emma Smith", 20000, 6.5)
    sav1.display()
    sav1.add_interest()
