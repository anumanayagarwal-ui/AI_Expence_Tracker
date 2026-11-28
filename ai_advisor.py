import tkinter as tk
import sqlite3


def open_ai_advisor():

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    # Total Income
    cursor.execute("""
        SELECT SUM(amount)
        FROM expenses
        WHERE type='Income'
    """)
    income = cursor.fetchone()[0]

    if income is None:
        income = 0

    # Total Expense
    cursor.execute("""
        SELECT SUM(amount)
        FROM expenses
        WHERE type='Expense'
    """)
    expense = cursor.fetchone()[0]

    if expense is None:
        expense = 0

    conn.close()

    balance = income - expense

    advice = ""

    if income == 0:
        advice = "No income record found.\nPlease add your income."

    elif expense == 0:
        advice = "No expense record found.\nStart tracking your expenses."

    elif balance > income * 0.5:
        advice = (
            "Excellent!\n\n"
            "You are saving more than 50% of your income.\n"
            "Keep it up!"
        )

    elif balance > 0:
        advice = (
            "Good Job!\n\n"
            "You are saving money.\n"
            "Try to reduce unnecessary expenses."
        )

    else:
        advice = (
            "Warning!\n\n"
            "Your expenses are higher than your income.\n"
            "Reduce your spending."
        )

    advisor = tk.Toplevel()
    advisor.title("AI Advisor")
    advisor.geometry("500x400")
    advisor.configure(bg="white")

    tk.Label(
        advisor,
        text="🤖 AI Financial Advisor",
        font=("Arial", 20, "bold"),
        bg="white",
        fg="blue"
    ).pack(pady=20)

    tk.Label(
        advisor,
        text=advice,
        font=("Arial", 14),
        bg="white",
        wraplength=450,
        justify="left"
    ).pack(pady=20)