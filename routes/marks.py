from flask import Blueprint, render_template, request, redirect, url_for, session
from models import db, Student, Marks

marks_bp = Blueprint("marks", __name__)


@marks_bp.route("/marks")
def view_marks_students():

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
        "marks/view_students_marks.html",
        students=students,
        search=search
    )


@marks_bp.route("/add_marks/<int:id>", methods=["GET", "POST"])
def add_marks(id):

    if "teacher" not in session:
        return redirect(url_for("auth.login"))

    student = Student.query.get_or_404(id)

    marks = Marks.query.filter_by(student_id=id).first()

    if request.method == "POST":

        if not marks:
            marks = Marks(student_id=id)

        marks.telugu = int(request.form["telugu"])
        marks.hindi = int(request.form["hindi"])
        marks.english = int(request.form["english"])
        marks.maths = int(request.form["maths"])
        marks.science = int(request.form["science"])
        marks.social = int(request.form["social"])

        # Total
        marks.total = (
            marks.telugu +
            marks.hindi +
            marks.english +
            marks.maths +
            marks.science +
            marks.social
        )

        # Percentage
        marks.percentage = round((marks.total / 600) * 100, 2)

        # Result
        if (
            marks.telugu >= 35 and
            marks.hindi >= 35 and
            marks.english >= 35 and
            marks.maths >= 35 and
            marks.science >= 35 and
            marks.social >= 35
        ):
            marks.result = "PASS"
        else:
            marks.result = "FAIL"

        # Grade
        if marks.percentage >= 90:
            marks.grade = "A+"
        elif marks.percentage >= 80:
            marks.grade = "A"
        elif marks.percentage >= 70:
            marks.grade = "B"
        elif marks.percentage >= 60:
            marks.grade = "C"
        elif marks.percentage >= 35:
            marks.grade = "D"
        else:
            marks.grade = "F"

        db.session.add(marks)
        db.session.commit()

        return redirect(url_for("marks.view_marks_students"))

    return render_template(
        "marks/add_marks.html",
        student=student,
        marks=marks
    )