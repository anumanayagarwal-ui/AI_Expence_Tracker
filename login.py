import tkinter as tk
from tkinter import messagebox


def open_login(root):

    login_window = tk.Toplevel(root)

    login_window.title("Login - AI Expense Tracker")
    login_window.geometry("400x350")
    login_window.configure(bg="#EAF6F6")

    # -------------------- Title --------------------

    title = tk.Label(
        login_window,
        text="🔐 AI Expense Tracker",
        font=("Arial", 20, "bold"),
        bg="#EAF6F6",
        fg="#004D40"
    )
    title.pack(pady=25)

    subtitle = tk.Label(
        login_window,
        text="Login to continue",
        font=("Arial", 12),
        bg="#EAF6F6"
    )
    subtitle.pack(pady=5)

    # -------------------- Username --------------------

    tk.Label(
        login_window,
        text="Username",
        font=("Arial", 11, "bold"),
        bg="#EAF6F6"
    ).pack(pady=(20, 5))

    username_entry = tk.Entry(
        login_window,
        width=30,
        font=("Arial", 12)
    )
    username_entry.pack()

    # -------------------- Password --------------------

    tk.Label(
        login_window,
        text="Password",
        font=("Arial", 11, "bold"),
        bg="#EAF6F6"
    ).pack(pady=(15, 5))

    password_entry = tk.Entry(
        login_window,
        width=30,
        font=("Arial", 12),
        show="*"
    )
    password_entry.pack()

    # -------------------- Login Function --------------------

    def login():

        username = username_entry.get().strip()
        password = password_entry.get().strip()

        if username == "" or password == "":
            messagebox.showerror(
                "Login Error",
                "Please enter username and password."
            )
            return

        # Demo login credentials
        if username == "admin" and password == "1234":

            messagebox.showinfo(
                "Login Successful",
                "Welcome to AI Expense Tracker! 🎉"
            )

            login_window.destroy()
            root.deiconify()

        else:

            messagebox.showerror(
                "Login Failed",
                "Invalid username or password."
            )

    # -------------------- Login Button --------------------

    login_button = tk.Button(
        login_window,
        text="Login",
        command=login,
        bg="#00897B",
        fg="white",
        font=("Arial", 12, "bold"),
        width=15,
        height=2
    )
    login_button.pack(pady=25)

    # -------------------- Demo Credentials --------------------

    credentials = tk.Label(
        login_window,
        text="Demo Login:\nUsername: admin\nPassword: 1234",
        font=("Arial", 9),
        bg="#EAF6F6",
        fg="#555555"
    )
    credentials.pack()

    username_entry.focus()