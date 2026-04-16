import sqlite3

# SAVE STUDENT RESPONSE
def save_response(student_id, menu_id, response):

    conn = sqlite3.connect("database/mess.db")
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO menu_responses (student_id, menu_id, response)
    VALUES (?, ?, ?)
    """, (student_id, menu_id, response))

    conn.commit()
    conn.close()

# GET MENU RESPONSES COUNT
def get_menu_responses(menu_id):

    conn = sqlite3.connect("database/mess.db")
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