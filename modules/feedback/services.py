from .models import save_feedback


def submit_feedback(student_id, food, rating, comment):

    save_feedback(student_id, food, rating, comment)