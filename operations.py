from data import account

def check_balance():
    print("Balance:", account["balance"])


def deposit():
    amount = int(input("Enter amount to deposit: "))
    account["balance"] += amount
    account["transactions"].append("Deposited " + str(amount))
    print("Deposit successful")


def withdraw():
    amount = int(input("Enter amount to withdraw: "))

    if amount > account["balance"]:
        print("Insufficient balance")
    else:
        account["balance"] -= amount
        account["transactions"].append("Withdrawn " + str(amount))
        print("Withdraw successful")


def show_transactions():
    print("\nTransactions:")

    if len(account["transactions"]) == 0:
        print("No transactions")
    else:
        for t in account["transactions"]:
            print(t)