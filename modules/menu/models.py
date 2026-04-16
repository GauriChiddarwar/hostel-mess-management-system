import sqlite3
from config import Config


def get_connection():
    return sqlite3.connect(Config.DATABASE)

# INSERT NEW MENU 
def insert_menu(date, breakfast, lunch, dinner):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO menu (date, breakfast, lunch, dinner)
        VALUES (?, ?, ?, ?)
    """, (date, breakfast, lunch, dinner))

    conn.commit()
    conn.close()


# GET LATEST MENU FOR STUDENTS
def get_latest_menu():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM menu ORDER BY id DESC LIMIT 1")

    menu = cursor.fetchone()

    conn.close()

    return menu

# SAVE STUDENT RESPONSE
def save_menu_response(student_id, menu_id, meal_type, response):
    """
    Save student's response for a specific meal (breakfast/lunch/dinner)
    """
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO menu_responses (student_id, menu_id, meal_type, response)
        VALUES (?, ?, ?, ?)
        """,
        (student_id, menu_id, meal_type, response)
    )

    conn.commit()
    conn.close()

# GET ALL MENUS FOR STAFF REPORT
def get_all_menus():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, date, breakfast, lunch, dinner
        FROM menu
        ORDER BY date DESC
    """)

    menus = cursor.fetchall()

    conn.close()

    return menus

# GET RESPONSE COUNT (EAT / SKIP)
def get_response_count(menu_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT response, COUNT(*)
        FROM menu_responses
        WHERE menu_id = ?
        GROUP BY response
    """, (menu_id,))

    data = cursor.fetchall()

    conn.close()

    return data