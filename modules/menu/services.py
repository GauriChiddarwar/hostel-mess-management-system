from .models import (
    get_latest_menu,
    save_menu_response,
    insert_menu,
    get_response_count
)
# FETCH LATEST MENU (Student)
def fetch_menu():
    return get_latest_menu()

# STUDENT RESPONSE SAVE
def submit_response(student_id, menu_id, meal_type, response):
    """
    Save student's response for a specific meal (breakfast/lunch/dinner)
    """
    save_menu_response(student_id, menu_id, meal_type, response)

# STAFF CREATE / PUBLISH MENU
def create_menu(date, breakfast, lunch, dinner):
    insert_menu(date, breakfast, lunch, dinner)
# FETCH RESPONSE COUNT 
def fetch_response_count(menu_id):
    return get_response_count(menu_id)
# FETCH RESPONSE COUNT PER MEAL 
def fetch_response_count_per_meal(menu_id):
    """
    Returns counts of Eat/Skip per meal type for a given menu_id.
    Output:
    {
        'breakfast': {'eat': 0, 'skip': 0},
        'lunch': {'eat': 0, 'skip': 0},
        'dinner': {'eat': 0, 'skip': 0}
    }
    """
    from .models import get_connection

    counts = {
        'breakfast': {'eat': 0, 'skip': 0},
        'lunch': {'eat': 0, 'skip': 0},
        'dinner': {'eat': 0, 'skip': 0},
    }

    conn = get_connection()
    cursor = conn.cursor()

    for meal in ['breakfast', 'lunch', 'dinner']:
        cursor.execute("""
            SELECT response, COUNT(*)
            FROM menu_responses
            WHERE menu_id = ? AND meal_type = ?
            GROUP BY response
        """, (menu_id, meal))

        rows = cursor.fetchall()

        for r in rows:
            resp = r[0].lower() 
            cnt = r[1]
            if resp == 'eat':
                counts[meal]['eat'] += cnt
            elif resp == 'skip':
                counts[meal]['skip'] += cnt

    conn.close()
    return counts