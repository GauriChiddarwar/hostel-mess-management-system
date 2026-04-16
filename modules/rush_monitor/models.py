import sqlite3
from config import Config


def get_connection():
    return sqlite3.connect(Config.DATABASE)


# UPDATE RUSH LEVEL 
def update_rush_level(level):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO rush_status (level) VALUES (?)",
        (level,)
    )

    conn.commit()
    conn.close()


# FETCH CURRENT RUSH LEVEL
def get_rush_level():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT level FROM rush_status ORDER BY id DESC LIMIT 1"
    )

    result = cursor.fetchone()

    conn.close()

    if result:
        return result[0]

    return "Low Rush"