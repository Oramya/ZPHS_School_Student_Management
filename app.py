import os

from flask import Flask
from config import Config
from models import db

from routes.auth import auth_bp
from routes.dashboard import dashboard_bp
from routes.student import student_bp
from routes.marks import marks_bp
from routes.report import report_bp
from routes.settings import settings_bp


app = Flask(__name__)

app.config["UPLOAD_FOLDER"] = "static/uploads/students"
app.config.from_object(Config)
app.secret_key =  os.environ.get("SECRET_KEY", "zphs_secret_key")

db.init_app(app)

with app.app_context():
    db.create_all()

app.register_blueprint(auth_bp)
app.register_blueprint(dashboard_bp)
app.register_blueprint(student_bp)
app.register_blueprint(marks_bp)
app.register_blueprint(report_bp)
app.register_blueprint(settings_bp)

if __name__ == "__main__":

    print(app.url_map)

    app.run(host="0.0.0.0", port=5000, debug=True)
app.config["SECRET_KEY"] = os.environ.get(
    "SECRET_KEY",
    "zphs_secret_key"
) 