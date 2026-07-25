import sqlite3

DATABASE_NAME = "data/edumentor.db"

def get_connection():
    return sqlite3.connect(DATABASE_NAME)