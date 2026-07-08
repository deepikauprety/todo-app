import sqlite3

connection = sqlite3.connect("todo.db")
cursor = connection.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    task TEXT NOT NULL,
    deadline TEXT,
    priority TEXT,
    status TEXT
)
""")

connection.commit()
connection.close()