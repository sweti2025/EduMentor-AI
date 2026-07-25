from database.db import get_connection
import sqlite3


def create_tables():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            full_name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            preference TEXT DEFAULT ''
        )
    """)

    conn.commit()
    cursor.execute("PRAGMA table_info(users)")
    columns = [row[1] for row in cursor.fetchall()]
    if "preference" not in columns:
        cursor.execute("ALTER TABLE users ADD COLUMN preference TEXT DEFAULT ''")
        conn.commit()

    conn.close()


def create_user(full_name, email, password, preference=""):
    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute(
            "INSERT INTO users (full_name, email, password, preference) VALUES (?, ?, ?, ?)",
            (full_name, email, password, preference)
        )
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False
    finally:
        conn.close()


def authenticate_user(email, password):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT full_name, preference FROM users WHERE email = ? AND password = ?",
        (email, password)
    )
    row = cursor.fetchone()
    conn.close()
    return (row[0], row[1]) if row else None