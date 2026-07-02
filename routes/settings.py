from flask import Blueprint, render_template, request, redirect, url_for, session

settings_bp = Blueprint("settings", __name__)


@settings_bp.route("/settings")
def settings():

    if "teacher" not in session:
        return redirect(url_for("auth.login"))

    return render_template("settings/settings.html")