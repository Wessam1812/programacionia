import sqlite3

def init_db():
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS results (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            filename TEXT,
            labels TEXT
        )
    """)

    conn.commit()
    conn.close()


def save_result(filename, labels):
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO results (filename, labels)
        VALUES (?, ?)
    """, (filename, labels))

    conn.commit()
    conn.close()