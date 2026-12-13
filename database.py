import sqlite3


def get_db_connection():
    connection = sqlite3.connect("todoApplication.db")
    connection.row_factory = sqlite3.Row
    return connection

def create_table():
    connection = get_db_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS todos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        description TEXT,
        priority TEXT,
        category TEXT,
        status TEXT,
        due_date TEXT,
        created_at TEXT
        );
    """)

    connection.commit()
    connection.close()