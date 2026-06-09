import sqlite3

conn = sqlite3.connect("quotation.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS quotations(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    product TEXT,
    quantity INTEGER,
    institution TEXT
)
""")

conn.commit()
conn.close()

print("Database Created")