from Expense import open_expense_window
from export import open_export_window
from login import open_login
from search import open_search_window
from ai_advisor import open_ai_advisor
from graphs import open_graph_window
from Income import open_income_window
from chatbot import open_chatbot
import tkinter as tk
from tkinter import messagebox

# Main Window
root = tk.Tk()
root.title("AI Expense Tracker")
root.geometry("800x500")
root.configure(bg="#EAF6F6")
# Heading
heading = tk.Label(
    root,
    text="🤖 AI Expense Tracker",
    font=("Arial", 24, "bold"),
    bg="#EAF6F6",
    fg="#004D40"
)
heading.pack(pady=20)

# Welcome Text
welcome = tk.Label(
    root,
    text="Welcome to your Personal Expense Manager",
    font=("Arial", 14),
    bg="#EAF6F6"
)
welcome.pack(pady=5)

# Function
def coming_soon():
    messagebox.showinfo("Info", "This feature will be added soon!")

# Buttons
btn1 = tk.Button(root, text="💰 Add Income", width=20, height=2, command=open_income_window)
btn1.pack(pady=10)

btn2 = tk.Button(root, text="💸 Add Expense", width=20, height=2, command=open_expense_window)
btn2.pack(pady=10)

btn3 = tk.Button(root, text="📊 View Report", width=20, height=2, command=open_graph_window)
btn3.pack(pady=10)

btn4 = tk.Button(
    root,
    text="🤖 AI Advisor",
    width=20,
    height=2,
    command=open_ai_advisor
)
btn4.pack(pady=10)

btn5=tk.Button(
    root,
    text="🔍 Search Transactions",
    font=("Arial", 12, "bold"),
    bg="#FF9800",
    fg="white",
    width=25,
    command=open_search_window
)
btn5.pack(pady=10)

btn6 = tk.Button(
    root,
    text="🤖 AI Chatbot",
    width=20,
    height=2,
    bg="#6A1B9A",
    fg="white",
    command=open_chatbot
)

btn6.pack(pady=10)

btn7 = tk.Button(
    root,
    text="📥 Export Report",
    width=20,
    height=2,
    bg="#00897B",
    fg="white",
    command=open_export_window
)

btn7.pack(pady=10)
root.withdraw()

open_login(root)

root.mainloop()
