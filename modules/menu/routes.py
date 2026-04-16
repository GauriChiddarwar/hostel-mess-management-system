from flask import Blueprint, render_template, request, redirect, session
from .services import fetch_menu, submit_response, create_menu, fetch_response_count, fetch_response_count_per_meal
from .models import get_all_menus
import sqlite3
import os

menu_bp = Blueprint("menu", __name__)

# Database path
DB_PATH = r"E:\gauri notes\ENGINEERING NOTES\7th semester\ApexaIQ Internship\Data Integration\Project\hostel-mess-management\database\mess.db"

def get_db_connection():
    """Create a DB connection safely."""
    if not os.path.exists(DB_PATH):
        print(f"DB file not found at {DB_PATH}")
        return None
    try:
        conn = sqlite3.connect(DB_PATH, timeout=10)
        conn.row_factory = sqlite3.Row  # Access columns by name
        return conn
    except sqlite3.Error as e:
        print("DB connection error:", e)
        return None
# STUDENT MENU PAGE
@menu_bp.route("/student/menu")
def student_menu():
    row = None
    conn = get_db_connection()
    if conn:
        try:
            with conn:
                cursor = conn.cursor()
                cursor.execute("SELECT * FROM menu ORDER BY date DESC LIMIT 1")
                row = cursor.fetchone()
        except sqlite3.Error as e:
            print("DB query error:", e)
        finally:
            conn.close()

    if row:
        menu = [
            {"meal_type": "breakfast", "items": row["breakfast"] if "breakfast" in row.keys() else ""},
            {"meal_type": "lunch", "items": row["lunch"] if "lunch" in row.keys() else ""},
            {"meal_type": "dinner", "items": row["dinner"] if "dinner" in row.keys() else ""},
        ]
        menu_id = row["id"] if "id" in row.keys() else None
    else:
        menu = []
        menu_id = None

    return render_template("student/menu_response.html", menu=menu, menu_id=menu_id)

# STUDENT RESPONSE
@menu_bp.route("/student/menu/respond", methods=["POST"])
def respond_menu():
    student_id = session.get("user_id", 1)
    menu_id = request.form.get("menu_id")
    meal_type = request.form.get("meal_type")
    response = request.form.get("response")

    submit_response(student_id, menu_id, meal_type, response)
    return redirect("/student/menu")

# STAFF PUBLISH MENU PAGE
@menu_bp.route("/staff/publish-menu", methods=["GET", "POST"])
def publish_menu():
    if request.method == "POST":
        date = request.form.get("date")
        breakfast_items = request.form.getlist("breakfast")
        lunch_items = request.form.getlist("lunch")
        dinner_items = request.form.getlist("dinner")

        breakfast = ", ".join(breakfast_items)
        lunch = ", ".join(lunch_items)
        dinner = ", ".join(dinner_items)

        create_menu(date, breakfast, lunch, dinner)
        return redirect("/staff/publish-menu")

    return render_template("staff/publish_menu.html")

# STAFF REPORT PAGE
@menu_bp.route("/staff/reports")
def menu_reports():
    menus = get_all_menus()
    reports = []

    for menu in menus:
        meal_counts = fetch_response_count_per_meal(menu[0])  # menu[0] = menu_id
        reports.append({
            "menu": menu,
            "breakfast_eat": meal_counts['breakfast']['eat'],
            "breakfast_skip": meal_counts['breakfast']['skip'],
            "lunch_eat": meal_counts['lunch']['eat'],
            "lunch_skip": meal_counts['lunch']['skip'],
            "dinner_eat": meal_counts['dinner']['eat'],
            "dinner_skip": meal_counts['dinner']['skip'],
        })

    return render_template("staff/reports.html", reports=reports)