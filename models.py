from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


# ----------------------------
# Teacher Table
# ----------------------------

class Teacher(db.Model):
    __tablename__ = "teachers"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)


# ----------------------------
# Student Table
# ----------------------------
class Student(db.Model):
    __tablename__ = "students"

    id = db.Column(db.Integer, primary_key=True)

    admission_no = db.Column(db.String(20), unique=True, nullable=False)
    roll_no = db.Column(db.String(20), nullable=False)

    student_name = db.Column(db.String(100), nullable=False)

    father_name = db.Column(db.String(100))
    mother_name = db.Column(db.String(100))

    gender = db.Column(db.String(10))
    dob = db.Column(db.String(20))

    class_name = db.Column(db.String(10))
    section = db.Column(db.String(5))

    phone = db.Column(db.String(15))
    village = db.Column(db.String(100))
    address = db.Column(db.Text)

    blood_group = db.Column(db.String(10))
    aadhar = db.Column(db.String(20))

    photo = db.Column(db.String(200), default="default.png")
    marks = db.relationship(
    "Marks",
    backref="student",
    uselist=False,
    cascade="all, delete"
)


class Marks(db.Model):

    __tablename__ = "marks"

    id = db.Column(db.Integer, primary_key=True)

    student_id = db.Column(
        db.Integer,
        db.ForeignKey("students.id"),
        nullable=False
    )

    telugu = db.Column(db.Integer, default=0)

    hindi = db.Column(db.Integer, default=0)

    english = db.Column(db.Integer, default=0)

    maths = db.Column(db.Integer, default=0)

    science = db.Column(db.Integer, default=0)

    social = db.Column(db.Integer, default=0)

    total = db.Column(db.Integer, default=0)

    percentage = db.Column(db.Float, default=0)

    grade = db.Column(db.String(5))

    result = db.Column(db.String(10))    


# ----------------------------
# Exam Table
# ----------------------------

class Exam(db.Model):
    __tablename__ = "exams"

    id = db.Column(db.Integer, primary_key=True)

    exam_name = db.Column(db.String(50), nullable=False)
