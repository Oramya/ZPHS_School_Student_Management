from flask import Blueprint, render_template, session, redirect, url_for
from models import Student, Marks
from sqlalchemy import func
from datetime import datetime

dashboard_bp = Blueprint("dashboard", __name__)


@dashboard_bp.route("/dashboard")
def dashboard():

    if "teacher" not in session:
        return redirect(url_for("auth.login"))

    total_students = Student.query.count()

    marks_entered = Marks.query.count()

    pass_students = Marks.query.filter_by(result="PASS").count()

    fail_students = Marks.query.filter_by(result="FAIL").count()
    

    
    class_counts = {}

    for i in range(1, 11):
        class_counts[str(i)] = Student.query.filter_by(class_name=str(i)).count()

    top_students = (
        Marks.query
        .order_by(Marks.percentage.desc())
        .limit(5)
        .all()
    )

    class_labels = list(class_counts.keys())
    class_values = list(class_counts.values())

    return render_template(
        "dashboard.html",

        total_students=total_students,
        marks_entered=marks_entered,
        pass_students=pass_students,
        fail_students=fail_students,
        class_counts=class_counts,

        class_labels=class_labels,
        class_values=class_values,

        
    )