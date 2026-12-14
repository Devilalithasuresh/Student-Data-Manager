from flask import Flask, render_template, request, redirect, url_for, Response, flash
import sqlite3
import csv
import io
import json
import os

app = Flask(__name__)
app.secret_key = "change-this-secret-key"
DB_NAME = "student_data.db"

# Ten student attributes are stored for every record.
FIELDS = [
    ("student_id", "Student ID"),
    ("student_name", "Student Name"),
    ("age", "Age"),
    ("department", "Department"),
    ("email", "Email"),
    ("phone", "Phone Number"),
    ("cgpa", "CGPA"),
    ("study_hours", "Study Hours per Day"),
    ("attendance", "Attendance Percentage"),
    ("year", "Year of Study"),
]

def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def initialize_database():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id TEXT NOT NULL UNIQUE,
                student_name TEXT NOT NULL,
                age INTEGER NOT NULL,
                department TEXT NOT NULL,
                email TEXT NOT NULL,
                phone TEXT NOT NULL,
                cgpa REAL NOT NULL,
                study_hours REAL NOT NULL,
                attendance REAL NOT NULL,
                year INTEGER NOT NULL
            )
        """)

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        try:
            values = {
                "student_id": request.form["student_id"].strip(),
                "student_name": request.form["student_name"].strip(),
                "age": int(request.form["age"]),
                "department": request.form["department"].strip(),
                "email": request.form["email"].strip(),
                "phone": request.form["phone"].strip(),
                "cgpa": float(request.form["cgpa"]),
                "study_hours": float(request.form["study_hours"]),
                "attendance": float(request.form["attendance"]),
                "year": int(request.form["year"]),
            }

            if not all(str(values[k]).strip() for k in
                       ["student_id", "student_name", "department", "email", "phone"]):
                raise ValueError("Please complete all fields.")
            if not 1 <= values["age"] <= 100:
                raise ValueError("Age must be between 1 and 100.")
            if not 0 <= values["cgpa"] <= 10:
                raise ValueError("CGPA must be between 0 and 10.")
            if values["study_hours"] < 0:
                raise ValueError("Study hours cannot be negative.")
            if not 0 <= values["attendance"] <= 100:
                raise ValueError("Attendance must be between 0 and 100.")
            if not 1 <= values["year"] <= 6:
                raise ValueError("Year of study must be between 1 and 6.")

            with get_connection() as conn:
                conn.execute("""
                    INSERT INTO students
                    (student_id, student_name, age, department, email, phone,
                     cgpa, study_hours, attendance, year)
                    VALUES
                    (:student_id, :student_name, :age, :department, :email, :phone,
                     :cgpa, :study_hours, :attendance, :year)
                """, values)
            flash("Student record saved successfully.", "success")
            return redirect(url_for("home"))
        except sqlite3.IntegrityError:
            flash("Student ID already exists. Please use a unique ID.", "error")
        except (ValueError, KeyError):
            flash("Please enter valid values in all fields.", "error")

    with get_connection() as conn:
        students = conn.execute("SELECT * FROM students ORDER BY id DESC").fetchall()
    return render_template("index.html", students=students)

@app.route("/export/csv")
def export_csv():
    with get_connection() as conn:
        rows = conn.execute("""
            SELECT student_id, student_name, age, department, email, phone,
                   cgpa, study_hours, attendance, year
            FROM students ORDER BY id
        """).fetchall()
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow([label for _, label in FIELDS])
    for row in rows:
        writer.writerow([row[key] for key, _ in FIELDS])
    return Response(
        output.getvalue(),
        mimetype="text/csv",
        headers={"Content-Disposition": "attachment; filename=student_data.csv"}
    )

@app.route("/export/json")
def export_json():
    with get_connection() as conn:
        rows = conn.execute("""
            SELECT student_id, student_name, age, department, email, phone,
                   cgpa, study_hours, attendance, year
            FROM students ORDER BY id
        """).fetchall()
    data = [dict(row) for row in rows]
    return Response(
        json.dumps(data, indent=4),
        mimetype="application/json",
        headers={"Content-Disposition": "attachment; filename=student_data.json"}
    )

if __name__ == "__main__":
    initialize_database()
    # Accessible to other devices on the same Wi-Fi/LAN.
    app.run(host="0.0.0.0", port=5000, debug=False)
