import os
import csv
import io
import json
from flask import Flask, render_template, request, redirect, url_for, Response, flash
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "change-this-for-deployment")

database_url = os.environ.get("DATABASE_URL", "sqlite:///student_data.db")
if database_url.startswith("postgres://"):
    database_url = database_url.replace("postgres://", "postgresql://", 1)

app.config["SQLALCHEMY_DATABASE_URI"] = database_url
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db = SQLAlchemy(app)

class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.String(50), unique=True, nullable=False)
    student_name = db.Column(db.String(120), nullable=False)
    age = db.Column(db.Integer, nullable=False)
    department = db.Column(db.String(80), nullable=False)
    email = db.Column(db.String(120), nullable=False)
    phone = db.Column(db.String(30), nullable=False)
    cgpa = db.Column(db.Float, nullable=False)
    study_hours = db.Column(db.Float, nullable=False)
    attendance = db.Column(db.Float, nullable=False)
    year = db.Column(db.Integer, nullable=False)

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

with app.app_context():
    db.create_all()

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
            if not all(values[k] for k in ["student_id", "student_name", "department", "email", "phone"]):
                raise ValueError()
            if not 1 <= values["age"] <= 100:
                raise ValueError()
            if not 0 <= values["cgpa"] <= 10:
                raise ValueError()
            if values["study_hours"] < 0:
                raise ValueError()
            if not 0 <= values["attendance"] <= 100:
                raise ValueError()
            if not 1 <= values["year"] <= 6:
                raise ValueError()

            student = Student(**values)
            db.session.add(student)
            db.session.commit()
            flash("Student record saved successfully.", "success")
            return redirect(url_for("home"))
        except Exception:
            db.session.rollback()
            flash("Invalid input or Student ID already exists. Check all fields and try again.", "error")

    students = Student.query.order_by(Student.id.desc()).all()
    return render_template("index.html", students=students)

@app.route("/export/csv")
def export_csv():
    students = Student.query.order_by(Student.id.asc()).all()
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow([label for _, label in FIELDS])
    for student in students:
        writer.writerow([getattr(student, key) for key, _ in FIELDS])
    return Response(
        output.getvalue(),
        mimetype="text/csv",
        headers={"Content-Disposition": "attachment; filename=student_data.csv"}
    )

@app.route("/export/json")
def export_json():
    students = Student.query.order_by(Student.id.asc()).all()
    data = [
        {key: getattr(student, key) for key, _ in FIELDS}
        for student in students
    ]
    return Response(
        json.dumps(data, indent=4),
        mimetype="application/json",
        headers={"Content-Disposition": "attachment; filename=student_data.json"}
    )

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
