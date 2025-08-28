import datetime

def log_transaction(action, amount, balance):
    """Log every transaction in a text file"""
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("transactions.txt", "a") as f:
        f.write(f"{now} | {action} | Amount: {amount} | Balance: {balance}\n")