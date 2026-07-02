from flask import Blueprint, render_template, session, redirect, url_for
from models import Student, Marks
report_bp = Blueprint("report", __name__)


@report_bp.route("/reports")
def all_reports():

    if "teacher" not in session:
        return redirect(url_for("auth.login"))

    students = Student.query.order_by(Student.roll_no).all()

    return render_template(
        "reports/all_reports.html",
        students=students
    )


@report_bp.route("/report/<int:id>")
def report_card(id):

    if "teacher" not in session:
        return redirect(url_for("auth.login"))

    student = Student.query.get_or_404(id)

    return render_template(
        "reports/report_card.html",
        student=student
    )
@report_bp.route("/top_performers")
def top_performers():

    if "teacher" not in session:
        return redirect(url_for("auth.login"))

    toppers = (
        Marks.query
        .join(Student)
        .order_by(Marks.percentage.desc())
        .limit(10)
        .all()
    )

    return render_template(
        "reports/top_performers.html",
        toppers=toppers
    )