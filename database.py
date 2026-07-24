import sqlite3

DATABASE_NAME = "todo.db"


def create_database():
    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            task TEXT NOT NULL,
            deadline TEXT,
            priority TEXT,
            status TEXT
        )
    """)

    connection.commit()
    connection.close()


def add_task(task, deadline, priority):
    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO tasks(task, deadline, priority, status)
        VALUES (?, ?, ?, ?)
    """, (task, deadline, priority, "Pending"))

    connection.commit()
    connection.close()


def get_tasks():
    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT task, deadline, priority, status
        FROM tasks
        ORDER BY id DESC
    """)

    tasks = cursor.fetchall()

    connection.close()

    return tasks


create_database()

