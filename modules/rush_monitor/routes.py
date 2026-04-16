from flask import Blueprint, render_template, request, redirect
from .services import set_rush, fetch_rush
from utils.helpers import get_current_time

rush_bp = Blueprint("rush", __name__)

# STAFF UPDATE RUSH PAGE
@rush_bp.route("/staff/rush", methods=["GET", "POST"])
def update_rush():

    if request.method == "POST":
        level = request.form.get("rush_level")
        set_rush(level)
        return redirect("/staff/rush")

    current = fetch_rush()
    current_time = get_current_time()  # <-- added current time here

    return render_template(
        "staff/rush_update.html",
        current=current,
        current_time=current_time   # <-- pass to template
    )

# STUDENT VIEW RUSH STATUS
@rush_bp.route("/student/rush-status")
def student_rush_status():
    level = fetch_rush()
    return render_template(
        "student/rush_status.html",
        level=level
    )