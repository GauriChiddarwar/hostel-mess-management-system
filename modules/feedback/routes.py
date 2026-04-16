from flask import Blueprint, render_template, request, redirect, session
from .services import submit_feedback

feedback_bp = Blueprint("feedback", __name__)


@feedback_bp.route("/student/feedback", methods=["GET", "POST"])
def student_feedback():

    if request.method == "POST":

        student_id = session.get("user_id", 1)

        food = request.form.get("food")
        rating = request.form.get("rating")
        comment = request.form.get("comment")

        submit_feedback(student_id, food, rating, comment)

        return redirect("/student/feedback")

    return render_template("student/feedback.html")