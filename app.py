from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

DATABASE = "students.db"


# =========================
# DATABASE CONNECTION
# =========================

def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


# =========================
# CREATE DATABASE TABLE
# =========================

def init_db():

    conn = get_db()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT UNIQUE NOT NULL,
            first_name TEXT NOT NULL,
            last_name TEXT NOT NULL,
            gender TEXT NOT NULL,
            dob TEXT NOT NULL,
            class_name TEXT NOT NULL,
            parent_name TEXT NOT NULL,
            phone TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()
def init_db():

    conn = get_db()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT UNIQUE NOT NULL,
            first_name TEXT NOT NULL,
            last_name TEXT NOT NULL,
            gender TEXT NOT NULL,
            dob TEXT NOT NULL,
            class_name TEXT NOT NULL,
            parent_name TEXT NOT NULL,
            phone TEXT NOT NULL
        )
    """)

    # CONTACT MESSAGES TABLE
    conn.execute("""
        CREATE TABLE IF NOT EXISTS contact_messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            subject TEXT NOT NULL,
            message TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()

# =========================
# DASHBOARD
# =========================

@app.route("/")
def index():

    conn = get_db()

    total_students = conn.execute(
        "SELECT COUNT(*) FROM students"
    ).fetchone()[0]

    male_students = conn.execute(
        "SELECT COUNT(*) FROM students WHERE gender = 'Male'"
    ).fetchone()[0]

    female_students = conn.execute(
        "SELECT COUNT(*) FROM students WHERE gender = 'Female'"
    ).fetchone()[0]

    classes = conn.execute(
        "SELECT COUNT(DISTINCT class_name) FROM students"
    ).fetchone()[0]

    conn.close()

    return render_template(
        "index.html",
        total_students=total_students,
        male_students=male_students,
        female_students=female_students,
        classes=classes
    )


# =========================
# VIEW STUDENTS
# =========================

@app.route("/students")
def students():

    conn = get_db()

    students = conn.execute(
        "SELECT * FROM students ORDER BY id DESC"
    ).fetchall()

    conn.close()

    return render_template(
        "students.html",
        students=students
    )


# =========================
# ADD STUDENT
# =========================

@app.route("/add-student", methods=["GET", "POST"])
def add_student():

    if request.method == "POST":

        student_id = request.form["student_id"]
        first_name = request.form["first_name"]
        last_name = request.form["last_name"]
        gender = request.form["gender"]
        dob = request.form["dob"]
        class_name = request.form["class"]
        parent_name = request.form["parent_name"]
        phone = request.form["phone"]

        conn = get_db()

        conn.execute("""
            INSERT INTO students (
                student_id,
                first_name,
                last_name,
                gender,
                dob,
                class_name,
                parent_name,
                phone
            )

            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            student_id,
            first_name,
            last_name,
            gender,
            dob,
            class_name,
            parent_name,
            phone
        ))

        conn.commit()
        conn.close()

        return redirect(url_for("students"))

    return render_template("add_student.html")
# =========================
# EDIT STUDENT
# =========================

@app.route("/edit-student/<int:id>", methods=["GET", "POST"])
def edit_student(id):

    conn = get_db()

    student = conn.execute(
        "SELECT * FROM students WHERE id = ?",
        (id,)
    ).fetchone()

    if student is None:
        conn.close()
        return "Student not found", 404

    if request.method == "POST":

        student_id = request.form["student_id"]
        first_name = request.form["first_name"]
        last_name = request.form["last_name"]
        gender = request.form["gender"]
        dob = request.form["dob"]
        class_name = request.form["class"]
        parent_name = request.form["parent_name"]
        phone = request.form["phone"]

        conn.execute("""
            UPDATE students

            SET
                student_id = ?,
                first_name = ?,
                last_name = ?,
                gender = ?,
                dob = ?,
                class_name = ?,
                parent_name = ?,
                phone = ?

            WHERE id = ?
        """, (
            student_id,
            first_name,
            last_name,
            gender,
            dob,
            class_name,
            parent_name,
            phone,
            id
        ))

        conn.commit()
        conn.close()

        return redirect(url_for("students"))

    conn.close()

    return render_template(
        "edit_student.html",
        student=student
    )
@app.route("/delete-student/<int:id>", methods=["POST"])
def delete_student(id):

    conn = get_db()

    conn.execute(
        "DELETE FROM students WHERE id = ?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect(url_for("students"))


# =========================
# ABOUT
# =========================

@app.route("/about")
def about():

    return render_template("about.html")


# =========================
# CONTACT
# =========================

# =========================
# CONTACT
# =========================

@app.route("/contact", methods=["GET", "POST"])
def contact():

    if request.method == "POST":

        name = request.form["name"].strip()
        email = request.form["email"].strip()
        subject = request.form["subject"].strip()
        message = request.form["message"].strip()

        # Make sure all fields contain information
        if not name or not email or not subject or not message:
            return "All fields are required", 400

        conn = get_db()

        conn.execute("""
            INSERT INTO contact_messages (
                name,
                email,
                subject,
                message
            )
            VALUES (?, ?, ?, ?)
        """, (
            name,
            email,
            subject,
            message
        ))

        conn.commit()
        conn.close()

        return redirect(url_for("contact", success="1"))

    success = request.args.get("success")

    return render_template(
        "contact.html",
        success=success
    )


# =========================
# START APPLICATION
# =========================

if __name__ == "__main__":

    init_db()

    app.run(debug=True)