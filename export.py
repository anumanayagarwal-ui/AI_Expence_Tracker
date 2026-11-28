import tkinter as tk
from tkinter import messagebox, filedialog
import sqlite3
import csv


def export_transactions():

    try:
        conn = sqlite3.connect("database.db")
        cursor = conn.cursor()

        cursor.execute("""
            SELECT id, category, amount, type, date
            FROM expenses
            ORDER BY id
        """)

        rows = cursor.fetchall()
        conn.close()

        if not rows:
            messagebox.showinfo(
                "Export Report",
                "No transactions available to export."
            )
            return

        file_path = filedialog.asksaveasfilename(
            title="Save Transaction Report",
            defaultextension=".csv",
            filetypes=[
                ("CSV Files", "*.csv"),
                ("All Files", "*.*")
            ],
            initialfile="expense_report.csv"
        )

        if not file_path:
            return

        with open(
            file_path,
            "w",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.writer(file)

            writer.writerow([
                "ID",
                "Category",
                "Amount",
                "Type",
                "Date"
            ])

            writer.writerows(rows)

        messagebox.showinfo(
            "Success",
            "Transaction report exported successfully!"
        )

    except Exception as e:

        messagebox.showerror(
            "Export Error",
            f"Something went wrong:\n\n{e}"
        )


def open_export_window():

    window = tk.Toplevel()
    window.title("Export Report")
    window.geometry("450x300")
    window.configure(bg="white")

    tk.Label(
        window,
        text="📥 Export Transaction Report",
        font=("Arial", 20, "bold"),
        bg="white",
        fg="#00695C"
    ).pack(pady=30)

    tk.Label(
        window,
        text="Export all your transactions\n"
             "into an Excel-compatible CSV file.",
        font=("Arial", 12),
        bg="white"
    ).pack(pady=10)

    tk.Button(
        window,
        text="📥 Export Report",
        command=export_transactions,
        bg="#4CAF50",
        fg="white",
        width=20,
        height=2,
        font=("Arial", 11, "bold")
    ).pack(pady=25)

    tk.Button(
        window,
        text="Close",
        command=window.destroy,
        bg="#757575",
        fg="white",
        width=15
    ).pack()