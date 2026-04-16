from .models import get_db_connection

def create_student(name, mess_id, year, branch):
    conn = get_db_connection()
    conn.execute(
        "INSERT INTO students (name, mess_id, year, branch) VALUES (?, ?, ?, ?)",
        (name, mess_id, year, branch)
    )
    conn.commit()
    conn.close()


def create_staff(name, staff_id):
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO staff (name, staff_id)
        VALUES (?, ?)
    """, (name, staff_id))

    conn.commit()
    conn.close()


def login_student(mess_id):
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM students WHERE mess_id = ?",
        (mess_id,)
    )

    student = cursor.fetchone()

    conn.close()

    return student


def login_staff(staff_id):
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM staff WHERE staff_id = ?",
        (staff_id,)
    )

    staff = cursor.fetchone()

    conn.close()

    return staff