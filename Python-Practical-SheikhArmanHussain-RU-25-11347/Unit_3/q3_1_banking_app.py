class BankAccount:
    total_accounts = 0
    interest_rate = 4.0

    def __init__(self, acc_no, holder, balance=0.0):
        self._acc_no = acc_no
        self.holder = holder
        self.__balance = balance
        self.history = [f"Account opened with balance {balance:.2f}"]
        BankAccount.total_accounts += 1

    @staticmethod
    def validate_account_number(acc_no):
        return acc_no.isdigit() and len(acc_no) == 6

    @classmethod
    def update_interest_rate(cls, new_rate):
        cls.interest_rate = new_rate

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            self.history.append(f"Deposited {amount:.2f}")
            print("Deposit successful.")
        else:
            print("Invalid deposit amount.")

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            self.history.append(f"Withdrew {amount:.2f}")
            print("Withdrawal successful.")
        else:
            print("Insufficient funds or invalid amount.")

    def transfer(self, target, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            target.__balance += amount
            self.history.append(f"Transferred {amount:.2f} to {target._acc_no}")
            target.history.append(f"Received {amount:.2f} from {self._acc_no}")
            print("Transfer successful.")
        else:
            print("Transfer failed.")

    def show_details(self):
        print(f"Account: {self._acc_no} | Holder: {self.holder} | Balance: {self.__balance:.2f} | Interest Rate: {BankAccount.interest_rate}%")
        print("History:", self.history)

accounts = {}

while True:
    print("\n1. Create Account  2. Deposit  3. Withdraw  4. Transfer  5. View Account  6. Update Interest Rate  7. Exit")
    ch = input("Choice: ").strip()

    if ch == "1":
        acc = input("Enter 6-digit account number: ").strip()
        if not BankAccount.validate_account_number(acc) or acc in accounts:
            print("Invalid or duplicate account number.")
            continue
        name = input("Holder name: ")
        bal = float(input("Initial balance: "))
        accounts[acc] = BankAccount(acc, name, bal)
        print(f"Account created. Total accounts: {BankAccount.total_accounts}")
    elif ch == "2":
        acc = input("Account number: ").strip()
        if acc in accounts:
            accounts[acc].deposit(float(input("Amount: ")))
    elif ch == "3":
        acc = input("Account number: ").strip()
        if acc in accounts:
            accounts[acc].withdraw(float(input("Amount: ")))
    elif ch == "4":
        src = input("From account: ").strip()
        dst = input("To account: ").strip()
        if src in accounts and dst in accounts:
            accounts[src].transfer(accounts[dst], float(input("Amount: ")))
    elif ch == "5":
        acc = input("Account number: ").strip()
        if acc in accounts:
            accounts[acc].show_details()
    elif ch == "6":
        BankAccount.update_interest_rate(float(input("New interest rate (%): ")))
        print("Interest rate updated.")
    elif ch == "7":
        break
