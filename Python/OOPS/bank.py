
class Bank:
    def __init__(self):
        self.__bank_identity = {
            "Name": "Bank of Nepal",
            "Head_office": "Kathmandu, Nepal",
            "Contact_details": "+01 535734678"
        }
        self.__accounts = {}
    def bank_details(self):
        for key, value in self.__bank_identity.items():
            print(f"{key}: {value}")
    def create_account(self, name, acc_no, phone_no):
        if acc_no in self.__accounts:
            print("Account already exists.")
            return
        self.__accounts[acc_no] = {
            "Name": name,
            "Phone": phone_no,
            "Balance": 0.00
        }
        print("Account created successfully.")
    def show_all_accounts(self):
        if not self.__accounts:
            print("No accounts available.")
            return
        print("\n------ ALL ACCOUNT HOLDERS ------")
        for acc_no, details in self.__accounts.items():
            print(f"Account Number: {acc_no}")
            print(f"Name: {details['Name']}")
            print(f"Phone: {details['Phone']}")
            print(f"Balance: {details['Balance']}")
            print("------------------------------")

    def deposit_money(self, acc_no, deposit_amount):

        if acc_no not in self.__accounts:
            print("Account does not exist.")
            return

        if deposit_amount <= 0:
            print("Invalid deposit amount.")
            return

        self.__accounts[acc_no]["Balance"] += deposit_amount

        print("Cash deposited successfully.")
        print(f"Current Balance: {self.__accounts[acc_no]['Balance']}")

    def withdraw_amount(self, acc_no, wid_amount):

        if acc_no not in self.__accounts:
            print("Account does not exist.")
            return

        if wid_amount <= 0:
            print("Invalid withdrawal amount.")
            return

        if wid_amount > self.__accounts[acc_no]["Balance"]:
            print("Insufficient balance.")
            return

        self.__accounts[acc_no]["Balance"] -= wid_amount

        print("Amount withdrawn successfully.")
        print(f"Current Balance: {self.__accounts[acc_no]['Balance']}")

    def check_balance(self, acc_no):

        if acc_no not in self.__accounts:
            print("Account does not exist.")
            return

        print(f"Current Balance: {self.__accounts[acc_no]['Balance']}")
