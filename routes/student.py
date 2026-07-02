from flask import Blueprint, render_template, request, redirect, url_for, session, current_app
from models import db, Student
import os
from werkzeug.utils import secure_filename

student_bp = Blueprint("student", __name__)

ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "gif"}


def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


def save_student_photo(photo):
    filename = "default.png"
    if photo and photo.filename:
        if not allowed_file(photo.filename):
            return None, "Only image files are allowed (png, jpg, jpeg, gif)."

        filename = secure_filename(photo.filename)
        upload_folder = current_app.config["UPLOAD_FOLDER"]
        os.makedirs(upload_folder, exist_ok=True)
        photo.save(os.path.join(upload_folder, filename))

    return filename, None


@student_bp.route("/add_student", methods=["GET", "POST"])
def add_student():
    if "teacher" not in session:
        return redirect(url_for("auth.login"))

    if request.method == "POST":
        existing_student = Student.query.filter_by(
            admission_no=request.form.get("admission_no")
        ).first()

        if existing_student:
            return render_template(
                "students/add_student.html",
                error="Admission Number already exists!"
            )

        photo = request.files.get("photo")
        filename, error = save_student_photo(photo)
        if error:
            return render_template("students/add_student.html", error=error)

        student = Student(
            admission_no=request.form.get("admission_no"),
            roll_no=request.form.get("roll_no"),
            student_name=request.form.get("student_name"),
            father_name=request.form.get("father_name"),
            mother_name=request.form.get("mother_name"),
            gender=request.form.get("gender"),
            dob=request.form.get("dob"),
            class_name=request.form.get("class_name"),
            section=request.form.get("section"),
            phone=request.form.get("phone"),
            village=request.form.get("village"),
            address=request.form.get("address"),
            blood_group=request.form.get("blood_group"),
            aadhar=request.form.get("aadhar"),
            photo=filename
        )

        db.session.add(student)
        db.session.commit()
        return redirect(url_for("dashboard.dashboard"))

    return render_template("students/add_student.html")


@student_bp.route("/students")
def view_students():

    if "teacher" not in session:
        return redirect(url_for("auth.login"))

    search = request.args.get("search", "")

    if search:
        students = Student.query.filter(
            (Student.student_name.ilike(f"%{search}%")) |
            (Student.roll_no.ilike(f"%{search}%")) |
            (Student.admission_no.ilike(f"%{search}%"))
        ).order_by(Student.roll_no).all()
    else:
        students = Student.query.order_by(Student.roll_no).all()

    return render_template(
        "students/view_students.html",
        students=students,
        search=search
    )


@student_bp.route("/search_student", methods=["GET", "POST"])
def search_student():
    if "teacher" not in session:
        return redirect(url_for("auth.login"))

    students = []
    if request.method == "POST":
        keyword = request.form.get("keyword", "")
        students = Student.query.filter(
            (Student.student_name.ilike(f"%{keyword}%")) |
            (Student.roll_no.ilike(f"%{keyword}%")) |
            (Student.admission_no.ilike(f"%{keyword}%"))
        ).all()

    return render_template("students/search_student.html", students=students)


@student_bp.route("/edit_student/<int:id>", methods=["GET", "POST"])
def edit_student(id):
    if "teacher" not in session:
        return redirect(url_for("auth.login"))

    student = Student.query.get_or_404(id)

    if request.method == "POST":
        student.roll_no = request.form.get("roll_no")
        student.student_name = request.form.get("student_name")
        student.father_name = request.form.get("father_name")
        student.mother_name = request.form.get("mother_name")
        student.gender = request.form.get("gender")
        student.dob = request.form.get("dob")
        student.class_name = request.form.get("class_name")
        student.section = request.form.get("section")
        student.phone = request.form.get("phone")
        student.village = request.form.get("village")
        student.address = request.form.get("address")
        student.blood_group = request.form.get("blood_group")
        student.aadhar = request.form.get("aadhar")

        photo = request.files.get("photo")
        if photo and photo.filename:
            if not allowed_file(photo.filename):
                return render_template(
                    "students/edit_student.html",
                    student=student,
                    error="Only image files are allowed (png, jpg, jpeg, gif)."
                )

            filename = secure_filename(photo.filename)
            upload_folder = current_app.config["UPLOAD_FOLDER"]
            os.makedirs(upload_folder, exist_ok=True)
            photo.save(os.path.join(upload_folder, filename))
            student.photo = filename

        db.session.commit()
        return redirect(url_for("student.view_students"))

    return render_template("students/edit_student.html", student=student)


@student_bp.route("/student_profile/<int:id>")
def student_profile(id):
    if "teacher" not in session:
        return redirect(url_for("auth.login"))

    student = Student.query.get_or_404(id)
    return render_template("students/profile.html", student=student)


@student_bp.route("/delete_student/<int:id>", methods=["POST"])
def delete_student(id):
    if "teacher" not in session:
        return redirect(url_for("auth.login"))

    student = Student.query.get_or_404(id)
    db.session.delete(student)
    db.session.commit()
    return redirect(url_for("student.view_students"))


@student_bp.route("/class/<class_name>")
def class_students(class_name):
    if "teacher" not in session:
        return redirect(url_for("auth.login"))

    students = Student.query.filter_by(
    
        class_name=class_name
    ).order_by(Student.roll_no).all()
    return render_template(
    "class_students.html", 
    students=students, 
    class_name=class_name
    )