import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3


def open_search_window():

    search_window = tk.Toplevel()
    search_window.title("Search Transactions")
    search_window.geometry("850x550")
    search_window.configure(bg="white")

    # ================= TITLE =================
    tk.Label(
        search_window,
        text="🔍 Search Transactions",
        font=("Arial", 20, "bold"),
        bg="white",
        fg="#00695C"
    ).pack(pady=15)

    # ================= SEARCH FRAME =================
    top_frame = tk.Frame(search_window, bg="white")
    top_frame.pack(pady=10)

    tk.Label(
        top_frame,
        text="Category",
        bg="white",
        font=("Arial", 11)
    ).grid(row=0, column=0, padx=10)

    category_entry = tk.Entry(top_frame, width=25)
    category_entry.grid(row=0, column=1)

    tk.Label(
        top_frame,
        text="Type",
        bg="white",
        font=("Arial", 11)
    ).grid(row=0, column=2, padx=10)

    type_box = ttk.Combobox(
        top_frame,
        values=["All", "Income", "Expense"],
        state="readonly",
        width=15
    )

    type_box.current(0)
    type_box.grid(row=0, column=3)

    # ================= TABLE =================
    columns = ("ID", "Category", "Amount", "Type", "Date")

    tree = ttk.Treeview(
        search_window,
        columns=columns,
        show="headings",
        height=15
    )

    for col in columns:
        tree.heading(col, text=col)
        tree.column(col, anchor="center", width=150)

    tree.pack(fill="both", expand=True, padx=20, pady=20)

    # ================= LOAD ALL =================
    def load_all():

        tree.delete(*tree.get_children())

        conn = sqlite3.connect("database.db")
        cursor = conn.cursor()

        cursor.execute("""
            SELECT id, category, amount, type, date
            FROM expenses
        """)

        rows = cursor.fetchall()

        conn.close()

        for row in rows:
            tree.insert("", tk.END, values=row)

    # ================= SEARCH =================
    def search():

        tree.delete(*tree.get_children())

        category = category_entry.get().strip()
        transaction_type = type_box.get()

        conn = sqlite3.connect("database.db")
        cursor = conn.cursor()

        if transaction_type == "All":

            cursor.execute("""
                SELECT id, category, amount, type, date
                FROM expenses
                WHERE LOWER(category) LIKE ?
            """, ('%' + category.lower() + '%',))

        else:

            cursor.execute("""
                SELECT id, category, amount, type, date
                FROM expenses
                WHERE LOWER(category) LIKE ?
                AND LOWER(type)=?
            """, (
                '%' + category.lower() + '%',
                transaction_type.lower()
            ))

        rows = cursor.fetchall()

        conn.close()

        if len(rows) == 0:
            messagebox.showinfo(
                "No Records",
                "No matching transactions found."
            )
            return

        for row in rows:
            tree.insert("", tk.END, values=row)

    # ================= DELETE =================
    def delete_record():

        selected = tree.selection()

        if not selected:
            messagebox.showerror(
                "Error",
                "Please select a record first."
            )
            return

        item = tree.item(selected[0])
        record_id = item["values"][0]

        answer = messagebox.askyesno(
            "Confirm Delete",
            "Do you want to delete this transaction?"
        )

        if answer:

            conn = sqlite3.connect("database.db")
            cursor = conn.cursor()

            cursor.execute(
                "DELETE FROM expenses WHERE id=?",
                (record_id,)
            )

            conn.commit()
            conn.close()

            messagebox.showinfo(
                "Success",
                "Transaction deleted successfully!"
            )

            load_all()

    # ================= BUTTONS =================
    button_frame = tk.Frame(search_window, bg="white")
    button_frame.pack(pady=10)

    tk.Button(
        button_frame,
        text="Search",
        command=search,
        bg="#4CAF50",
        fg="white",
        width=15,
        font=("Arial", 11, "bold")
    ).grid(row=0, column=0, padx=10)

    tk.Button(
        button_frame,
        text="Show All",
        command=load_all,
        bg="#2196F3",
        fg="white",
        width=15,
        font=("Arial", 11, "bold")
    ).grid(row=0, column=1, padx=10)

    tk.Button(
        button_frame,
        text="Delete",
        command=delete_record,
        bg="#F44336",
        fg="white",
        width=15,
        font=("Arial", 11, "bold")
    ).grid(row=0, column=2, padx=10)

    tk.Button(
        button_frame,
        text="Close",
        command=search_window.destroy,
        bg="gray",
        fg="white",
        width=15,
        font=("Arial", 11, "bold")
    ).grid(row=0, column=3, padx=10)

    load_all()