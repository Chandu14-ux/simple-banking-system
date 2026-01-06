# Simple Banking System with GUI
import tkinter as tk
from tkinter import messagebox
import json
import os

# File to store user data
DATA_FILE = "bank_data.json"

# Load existing data or create empty
if os.path.exists(DATA_FILE):
    with open(DATA_FILE, "r") as f:
        users = json.load(f)
else:
    users = {}

# Save data function
def save_data():
    with open(DATA_FILE, "w") as f:
        json.dump(users, f, indent=4)

# ----------------- GUI Functions -----------------

def create_account():
    username = entry_username.get()
    password = entry_password.get()
    if username in users:
        messagebox.showerror("Error", "Username already exists!")
        return
    if username == "" or password == "":
        messagebox.showerror("Error", "Please enter both username and password!")
        return
    users[username] = {"password": password, "balance": 0}
    save_data()
    messagebox.showinfo("Success", f"Account created for {username}!")
    entry_username.delete(0, tk.END)
    entry_password.delete(0, tk.END)

def login_user():
    username = entry_username.get()
    password = entry_password.get()
    if username not in users:
        messagebox.showerror("Error", "User not found!")
        return
    if users[username]["password"] != password:
        messagebox.showerror("Error", "Incorrect password!")
        return
    messagebox.showinfo("Success", f"Welcome {username}!")
    open_bank_window(username)

def open_bank_window(user):
    bank_window = tk.Toplevel(root)
    bank_window.title(f"{user}'s Account")
    bank_window.geometry("350x300")

    def deposit_money():
        amount = entry_amount.get()
        try:
            amount = float(amount)
            if amount <= 0:
                raise ValueError
        except:
            messagebox.showerror("Error", "Enter a valid amount!")
            return
        users[user]["balance"] += amount
        save_data()
        messagebox.showinfo("Success", f"Deposited ₹{amount}\nCurrent Balance: ₹{users[user]['balance']}")
        entry_amount.delete(0, tk.END)

    def withdraw_money():
        amount = entry_amount.get()
        try:
            amount = float(amount)
            if amount <= 0:
                raise ValueError
        except:
            messagebox.showerror("Error", "Enter a valid amount!")
            return
        if amount > users[user]["balance"]:
            messagebox.showerror("Error", "Insufficient balance!")
            return
        users[user]["balance"] -= amount
        save_data()
        messagebox.showinfo("Success", f"Withdrew ₹{amount}\nCurrent Balance: ₹{users[user]['balance']}")
        entry_amount.delete(0, tk.END)

    def check_balance():
        messagebox.showinfo("Balance", f"Current Balance: ₹{users[user]['balance']}")

    tk.Label(bank_window, text=f"Welcome {user}", font=("Arial", 14)).pack(pady=10)
    tk.Label(bank_window, text="Amount:").pack()
    entry_amount = tk.Entry(bank_window)
    entry_amount.pack(pady=5)

    tk.Button(bank_window, text="Deposit", width=15, command=deposit_money).pack(pady=5)
    tk.Button(bank_window, text="Withdraw", width=15, command=withdraw_money).pack(pady=5)
    tk.Button(bank_window, text="Check Balance", width=15, command=check_balance).pack(pady=5)
    tk.Button(bank_window, text="Logout", width=15, command=bank_window.destroy).pack(pady=5)

# ----------------- Main Window -----------------

root = tk.Tk()
root.title("Simple Banking System")
root.geometry("400x250")

tk.Label(root, text="Simple Banking System", font=("Arial", 16)).pack(pady=10)

tk.Label(root, text="Username:").pack()
entry_username = tk.Entry(root)
entry_username.pack(pady=5)

tk.Label(root, text="Password:").pack()
entry_password = tk.Entry(root, show="*")
entry_password.pack(pady=5)

tk.Button(root, text="Create Account", width=15, command=create_account).pack(pady=5)
tk.Button(root, text="Login", width=15, command=login_user).pack(pady=5)

root.mainloop()