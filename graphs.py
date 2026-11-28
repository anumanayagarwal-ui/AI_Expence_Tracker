import tkinter as tk
import sqlite3
from tkinter import messagebox
import matplotlib.pyplot as plt


def open_graph_window():

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    # Total Income
    cursor.execute("""
SELECT SUM(amount)
FROM expenses
WHERE LOWER(type)='income'
""")
    income = cursor.fetchone()[0]

    if income is None:
        income = 0

    # Total Expense
    cursor.execute("""
SELECT SUM(amount)
FROM expenses
WHERE LOWER(type)='expense'
""")
    expense = cursor.fetchone()[0]

    if expense is None:
        expense = 0

    conn.close()

    if income == 0 and expense == 0:
        messagebox.showinfo("No Data", "No records found.")
        return

    # ---------------- PIE CHART ----------------

    labels = ["Income", "Expense"]
    values = [income, expense]

    plt.figure(figsize=(5,5))
    plt.pie(
        values,
        labels=labels,
        autopct="%1.1f%%",
        startangle=90
    )

    plt.title("Income vs Expense")

    # ---------------- BAR CHART ----------------

    plt.figure(figsize=(5,5))

    plt.bar(
        ["Income", "Expense"],
        [income, expense]
    )

    plt.title("Income vs Expense")
    plt.ylabel("Amount")

    plt.show()