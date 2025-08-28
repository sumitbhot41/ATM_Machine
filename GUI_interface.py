import tkinter as tk
from tkinter import messagebox
import datetime


class ATM:
    def __init__(self, root):
        self.root = root
        self.root.title("ATM Machine")
        self.root.geometry("400x400")

        self.pin = "1234"
        self.balance = 5000.00
        self.attempts = 3

        self.login_screen()

    # ---------- Login Screen ----------
    def login_screen(self):
        self.clear_screen()

        tk.Label(self.root, text="Enter 4-digit PIN", font=("Arial", 14)).pack(pady=20)
        self.pin_entry = tk.Entry(self.root, show="*", font=("Arial", 14))
        self.pin_entry.pack(pady=10)

        tk.Button(self.root, text="Login", font=("Arial", 12), command=self.check_pin).pack(pady=10)

    def check_pin(self):
        entered_pin = self.pin_entry.get()
        if entered_pin == self.pin:
            self.menu_screen()
        else:
            self.attempts -= 1
            if self.attempts > 0:
                messagebox.showerror("Error", f"Incorrect PIN! {self.attempts} attempt(s) left.")
            else:
                messagebox.showerror("Blocked", "Card Blocked! Too many incorrect attempts.")
                self.root.destroy()

    # ---------- Menu ----------
    def menu_screen(self):
        self.clear_screen()

        tk.Label(self.root, text="ATM Menu", font=("Arial", 16, "bold")).pack(pady=20)
        tk.Button(self.root, text="Check Balance", width=20, font=("Arial", 12), command=self.check_balance).pack(pady=10)
        tk.Button(self.root, text="Deposit Money", width=20, font=("Arial", 12), command=self.deposit_money).pack(pady=10)
        tk.Button(self.root, text="Withdraw Money", width=20, font=("Arial", 12), command=self.withdraw_money).pack(pady=10)
        tk.Button(self.root, text="View Transactions", width=20, font=("Arial", 12), command=self.view_transactions).pack(pady=10)
        tk.Button(self.root, text="Exit", width=20, font=("Arial", 12), command=self.root.quit).pack(pady=10)

    # ---------- Helper: Log Transactions ----------
    def log_transaction(self, action, amount=0):
        now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open("transactions.txt", "a") as f:
            f.write(f"{now} | {action} | Amount: {amount} | Balance: {self.balance}\n")

    # ---------- Features ----------
    def check_balance(self):
        self.log_transaction("Check Balance")
        messagebox.showinfo("Balance", f"Your balance is: ₹{self.balance:.2f}")

    def deposit_money(self):
        def deposit():
            try:
                amount = float(entry.get())
                self.balance += amount
                self.log_transaction("Deposit", amount)
                messagebox.showinfo("Success", f"Deposited ₹{amount:.2f}\nNew Balance: ₹{self.balance:.2f}")
                top.destroy()
            except ValueError:
                messagebox.showerror("Error", "Enter numbers only!")

        top = tk.Toplevel(self.root)
        top.title("Deposit Money")
        tk.Label(top, text="Enter amount:").pack(pady=5)
        entry = tk.Entry(top)
        entry.pack(pady=5)
        tk.Button(top, text="Deposit", command=deposit).pack(pady=5)

    def withdraw_money(self):
        def withdraw():
            try:
                amount = float(entry.get())
                if amount <= self.balance:
                    self.balance -= amount
                    self.log_transaction("Withdraw", amount)
                    messagebox.showinfo("Success", f"Withdrawn ₹{amount:.2f}\nRemaining Balance: ₹{self.balance:.2f}")
                    top.destroy()
                else:
                    messagebox.showerror("Error", "Insufficient balance!")
            except ValueError:
                messagebox.showerror("Error", "Enter numbers only!")

        top = tk.Toplevel(self.root)
        top.title("Withdraw Money")
        tk.Label(top, text="Enter amount:").pack(pady=5)
        entry = tk.Entry(top)
        entry.pack(pady=5)
        tk.Button(top, text="Withdraw", command=withdraw).pack(pady=5)

    def view_transactions(self):
        try:
            with open("transactions.txt", "r") as f:
                data = f.readlines()[-5:]  # last 5 transactions
            history = "".join(data) if data else "No transactions yet."
        except FileNotFoundError:
            history = "No transactions yet."

        messagebox.showinfo("Mini Statement", history)

    # ---------- Clear Screen ----------
    def clear_screen(self):
        for widget in self.root.winfo_children():
            widget.destroy()


# Run the app
root = tk.Tk()
app = ATM(root)
root.mainloop()