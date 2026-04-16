import sqlite3
from config import Config

def get_db_connection():
    conn = sqlite3.connect(Config.DATABASE)
    conn.row_factory = sqlite3.Row
    return conn
def init_db():
    conn = get_db_connection()
    conn.execute("""
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        mess_id TEXT NOT NULL UNIQUE,
        year INTEGER NOT NULL,
        branch TEXT NOT NULL
    )
    """)
    conn.commit()
    conn.close()