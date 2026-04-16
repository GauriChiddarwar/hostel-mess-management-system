from flask import Blueprint, render_template, request, redirect, session
from .services import calculate_expected_students_by_meal, submit_response 
import sqlite3
import os

food_waste_bp = Blueprint("food_waste", __name__)

# DATABASE PATH
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DB_PATH = os.path.join(BASE_DIR, "database", "mess.db")

# STUDENT MENU RESPONSE
@food_waste_bp.route("/student/menu/respond", methods=["POST"])
def menu_response():
    student_id = session.get("student_id")
    menu_id = request.form["menu_id"]
    meal_type = request.form["meal_type"]
    response = request.form["response"]

    submit_response(student_id, menu_id, meal_type, response)
    return redirect("/student/dashboard")

# FOOD WASTE REPORT
@food_waste_bp.route("/staff/food-waste/<int:menu_id>")
def food_waste_report(menu_id):
    
    meal_results = calculate_expected_students_by_meal(menu_id)

    return render_template(
        "staff/food_waste.html",
        meal_results=meal_results
    )