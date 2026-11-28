import sqlite3

# Connect to database
conn = sqlite3.connect("database.db")

# Create cursor
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    category TEXT,
    amount REAL,
    type TEXT,
    date TEXT
)
""")

conn.commit()
conn.close()

print("Database Created Successfully!")