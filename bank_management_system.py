"""Bank Management System built with Python OOP."""


class BankAccount:

    total_account = 0
    all_account = []
    def __init__(self,acc_no,acc_h,acc_type,balance):

        if BankAccount.valid_balance(balance) and BankAccount.valid_account_type(acc_type) and BankAccount.valid_account_no(acc_no):
            self.account_no = acc_no
            self.account_holder = acc_h
            self.account_type = acc_type
            self.__balance = balance
            BankAccount.total_account += 1
            BankAccount.all_account.append(self)
            self.transactions = []
        else:
            print("Invalid Balance or Account type or Account number, cannot create account")


    def display (self):
        print(f"Account Number :      {self.account_no}")
        print(f"Account Holder Name : {self.account_holder}")
        print(f"Account Type :        {self.account_type}")
        print(f"Account Balance :     {self.__balance}")
        print("=====================================================")

    @classmethod
    def dis_total_account(cls):
        print(cls.total_account)

    @staticmethod
    def valid_for_transaction (amount):
        return amount > 0

    def deposit (self,deposit_amt):
        if BankAccount.valid_for_transaction(deposit_amt):
            self.__balance = self.__balance + deposit_amt
            self.transactions.append(f"Deposit : {deposit_amt}")
            return self.__balance
        else:
            print( "Invalid amount" )

    def withdraw (self,withdraw_amt):
        if BankAccount.valid_for_transaction(withdraw_amt) and withdraw_amt <= self.__balance:
            self.__balance = self.__balance - withdraw_amt
            self.transactions.append(f"Withdraw : {withdraw_amt}")
            return self.__balance   
        elif withdraw_amt > self.__balance :
            print("Insufficient Balance....")
        else:
            print("Invalid amount.....")

    def check_balance (self):
        print(f"The current balance :- {self.__balance}")
    
    @staticmethod
    def valid_balance (balance):
        return balance >= 0

    @staticmethod
    def valid_account_type (account_type):
        return account_type == "saving" or account_type == "current" 

    
    @staticmethod
    def valid_account_no (account_no):
        return len(str(account_no)) == 4

    def display_transaction(self):

        for transaction in self.transactions:
            print(transaction)  

    @classmethod
    def find_account (cls,acct_no):
        for account in BankAccount.all_account:
            if account.account_no == acct_no:
                return account

        print("Account not found...")
        return None


bank_account_1 = BankAccount(8080, "Vijaykumar Bura", "saving", 6000)
bank_account_2 = BankAccount(8181, "Sneha Dixit", "current", 5000)

bank_account_1.display()
bank_account_2.display()

bank_account_1.deposit(4000)
bank_account_1.withdraw(2000)
bank_account_1.withdraw(50000)   # shows the insufficient balance check
bank_account_1.check_balance()
bank_account_1.display_transaction()

print("Total accounts:")
BankAccount.dis_total_account()
BankAccount.find_account(9999)
