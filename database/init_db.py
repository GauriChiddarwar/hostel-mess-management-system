import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "database", "mess.db")


def init_db():

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # STUDENT TABLE
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        mess_id TEXT UNIQUE NOT NULL,
        year TEXT,
        branch TEXT,
        role TEXT DEFAULT 'student'
    )
    """)

    # STAFF TABLE
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS staff (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        staff_id TEXT UNIQUE NOT NULL,
        role TEXT DEFAULT 'staff'
    )
    """)

    
    # MENU TABLE
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS menu (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        date TEXT NOT NULL,
        breakfast TEXT,
        lunch TEXT,
        dinner TEXT
    )
    """)


    # MENU RESPONSE TABLE
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS menu_responses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER,
    menu_id INTEGER,
    meal TEXT,
    response TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)
    # RUSH MONITOR TABLE
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS rush_status (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        level TEXT,
        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    # FEEDBACK TABLE
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS feedback (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id INTEGER,
        food TEXT,
        rating INTEGER,
        comment TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()

    print("Database Initialized Successfully")


if __name__ == "__main__":
    init_db()