from transaction_logger import log_transaction

def handle_check_balance(balance):
    """Return balance and log action"""
    log_transaction("Check Balance", 0, balance)
    return balance


def handle_deposit(balance, amount):
    """Deposit money and return new balance"""
    if amount <= 0:
        raise ValueError("Deposit amount must be greater than 0")
    balance += amount
    log_transaction("Deposit", amount, balance)
    return balance


def handle_withdraw(balance, amount):
    """Withdraw money if balance is sufficient"""
    if amount <= 0:
        raise ValueError("Withdrawal amount must be greater than 0")
    if amount > balance:
        raise ValueError("Insufficient Balance")
    balance -= amount
    log_transaction("Withdraw", amount, balance)
    return balance