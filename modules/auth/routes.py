from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from .services import create_student, login_student, login_staff
from .models import get_db_connection
from utils.helpers import get_daily_quote

auth_bp = Blueprint("auth", __name__, url_prefix="/auth")

# SIGNUP 
@auth_bp.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        name = request.form.get("student_name", "").strip()
        mess_id = request.form.get("mess_id", "").strip()
        year = request.form.get("year", "").strip()
        branch = request.form.get("branch", "").strip()

        if not (name and mess_id and year and branch):
            flash("All fields are required!", "error")
            return redirect(url_for("auth.signup"))

        conn = get_db_connection()
        existing = conn.execute("SELECT * FROM students WHERE mess_id = ?", (mess_id,)).fetchone()
        if existing:
            flash("This Mess ID is already registered. You cannot signup again.", "error")
            conn.close()
            return redirect(url_for("auth.signup"))

        create_student(name, mess_id, year, branch)
        conn.close()
        flash("Account created successfully! Please login.", "success")
        return redirect(url_for("auth.login"))

    return render_template("auth/signup.html")

# LOGIN
@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        role = request.form.get("role", "").lower()

        if role == "student":
            mess_id = request.form.get("mess_id", "").strip()
            if not mess_id:
                flash("Please enter your Mess ID", "error")
                return redirect(url_for("auth.login"))

            student = login_student(mess_id)
            if student:
                session["user"] = student["name"]
                session["role"] = "student"
                session["user_id"] = student["id"]
                return redirect("/student/dashboard")
            else:
                flash("Invalid Mess ID", "error")
                return redirect(url_for("auth.login"))

        elif role == "staff":
            staff_id = request.form.get("staff_id", "").strip()
            if not staff_id:
                flash("Please enter your Staff ID", "error")
                return redirect(url_for("auth.login"))

            staff = login_staff(staff_id)
            if staff:
                session["user"] = staff["name"]
                session["role"] = "staff"
                session["user_id"] = staff["id"]
                return redirect("/staff/dashboard")
            else:
                flash("Invalid Staff ID", "error")
                return redirect(url_for("auth.login"))

        else:
            flash("Please select a valid role", "error")
            return redirect(url_for("auth.login"))

    return render_template("auth/login.html")

# LOGOUT
@auth_bp.route("/logout")
def logout():
    session.clear()
    flash("Logged out successfully.", "success")
    return redirect(url_for("auth.login"))


# STUDENT DASHBOARD 
student_bp = Blueprint("student", __name__, url_prefix="/student")

@student_bp.route("/dashboard")
def dashboard():
    quote = get_daily_quote() 
    return render_template("student/dashboard.html", quote=quote)