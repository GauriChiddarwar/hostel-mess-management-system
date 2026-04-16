import sqlite3
from config import Config


def get_connection():
    return sqlite3.connect(Config.DATABASE)


def save_feedback(student_id, food, rating, comment):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO feedback (student_id, food, rating, comment)
    VALUES (?, ?, ?, ?)
    """, (student_id, food, rating, comment))

    conn.commit()
    conn.close()