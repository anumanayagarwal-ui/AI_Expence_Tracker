import tkinter as tk
from tkinter import messagebox
import sqlite3


def open_income_window():

    income_window = tk.Toplevel()
    income_window.title("Add Income")
    income_window.geometry("400x450")
    income_window.configure(bg="white")

    tk.Label(
        income_window,
        text="Add Income",
        font=("Arial", 20, "bold"),
        bg="white"
    ).pack(pady=15)

    # Category
    tk.Label(
        income_window,
        text="Income source",
        bg="white"
    ).pack()

    category = tk.Entry(income_window, width=30)
    category.pack(pady=5)

    # Amount
    tk.Label(
        income_window,
        text="Amount",
        bg="white"
    ).pack()

    amount = tk.Entry(income_window, width=30)
    amount.pack(pady=5)

    # Date
    tk.Label(
        income_window,
        text="Date",
        bg="white"
    ).pack()

    date = tk.Entry(income_window, width=30)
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
        """, (cat, amt, "Income", dt))

        conn.commit()
        conn.close()

        messagebox.showinfo("Success", "Income Saved Successfully!")

        category.delete(0, tk.END)
        amount.delete(0, tk.END)
        date.delete(0, tk.END)
        date.insert(0, "01-08-2026")

    # ================= SAVE BUTTON =================
    tk.Button(
        income_window,
        text="Save Income",
        bg="green",
        fg="white",
        width=20,
        height=2,
        command=save
    ).pack(pady=25)