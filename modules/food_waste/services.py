import sqlite3
from config import Config
from .models import get_menu_responses
# DATABASE CONNECTION
def get_connection():
    return sqlite3.connect(Config.DATABASE)

# CALCULATE EXPECTED STUDENTS & CATEGORY WISE QUANTITY
def calculate_expected_students_by_meal(menu_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT meal_type, response
        FROM menu_responses
        WHERE menu_id = ?
    """, (menu_id,))

    rows = cursor.fetchall()
    conn.close()

    meal_results = {
        "breakfast": {"confirmed":0, "skipped":0, "no_response":0, "estimated_extra":0, "expected_students":0},
        "lunch": {"confirmed":0, "skipped":0, "no_response":0, "estimated_extra":0, "expected_students":0},
        "dinner": {"confirmed":0, "skipped":0, "no_response":0, "estimated_extra":0, "expected_students":0},
    }

    total_students = 5 

    for meal in ["breakfast", "lunch", "dinner"]:
        confirmed = skipped = 0

        for row in rows:
            
            if row[0] is None:
                continue  

            if row[0].lower() != meal:
                continue

            response = row[1]
            if response is None:
                continue

            if response.lower() == "eat":
                confirmed += 1
            elif response.lower() == "skip":
                skipped += 1

        no_response = total_students - (confirmed + skipped)
        if no_response < 0:
            no_response = 0

        estimated_extra = int(no_response * 0.3)
        expected_students = confirmed + estimated_extra

        meal_results[meal] = {
            "confirmed": confirmed,
            "skipped": skipped,
            "no_response": no_response,
            "estimated_extra": estimated_extra,
            "expected_students": expected_students
        }

    return meal_results

# SAVE STUDENT RESPONSE
def submit_response(student_id, menu_id, meal_type, response):
    """
    Save student response for a specific meal.
    Uses INSERT OR REPLACE to prevent duplicates
    """
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT OR REPLACE INTO menu_responses(student_id, menu_id, meal, response)
        VALUES (?, ?, ?, ?)
    """, (student_id, menu_id, meal_type, response))

    conn.commit()
    conn.close()


# HISTORICAL RESPONSE ANALYSIS
def get_response_history():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT 
            menu_id,
            SUM(CASE WHEN response='eat' THEN 1 ELSE 0 END) as confirmed,
            SUM(CASE WHEN response='skip' THEN 1 ELSE 0 END) as skipped
        FROM menu_responses
        GROUP BY menu_id
        ORDER BY menu_id
    """)

    data = cursor.fetchall()
    conn.close()

    return data