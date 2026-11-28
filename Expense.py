import tkinter as tk
from tkinter import messagebox
import sqlite3


def open_expense_window():

    expense_window = tk.Toplevel()
    expense_window.title("Add Expense")
    expense_window.geometry("400x450")
    expense_window.configure(bg="white")

    tk.Label(
        expense_window,
        text="Add Expense",
        font=("Arial", 20, "bold"),
        bg="white"
    ).pack(pady=15)

    # Category
    tk.Label(
        expense_window,
        text="Category",
        bg="white"
    ).pack()

    category = tk.Entry(expense_window, width=30)
    category.pack(pady=5)

    # Amount
    tk.Label(
        expense_window,
        text="Amount",
        bg="white"
    ).pack()

    amount = tk.Entry(expense_window, width=30)
    amount.pack(pady=5)

    # Date
    tk.Label(
        expense_window,
        text="Date",
        bg="white"
    ).pack()

    date = tk.Entry(expense_window, width=30)
    date.insert(0, "01-08-2026")
    date.pack(pady=5)

    # ================= SAVE FUNCTION =================
    def save():

        cat = category.get()
        amt = amount.get()
        dt = date.get()

        if cat == "" or amt == "" or dt == "":
            messagebox.showerror("Error", "Please fill all fields.")
            return

        try:
            amt = float(amt)
        except:
            messagebox.showerror("Error", "Amount must be a number.")
            return

        conn = sqlite3.connect("database.db")
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO expenses(category, amount, type, date)
            VALUES (?, ?, ?, ?)
        """, (cat, amt, "Expense", dt))

        conn.commit()
        conn.close()

        messagebox.showinfo("Success", "Expense Saved Successfully!")

        category.delete(0, tk.END)
        amount.delete(0, tk.END)
        date.delete(0, tk.END)
        date.insert(0, "01-08-2026")

    # ================= SAVE BUTTON =================
    tk.Button(
        expense_window,
        text="Save Expense",
        bg="green",
        fg="white",
        width=20,
        height=2,
        command=save
    ).pack(pady=25)