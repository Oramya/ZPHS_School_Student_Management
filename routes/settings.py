from flask import Blueprint, render_template, request, redirect, url_for

settings_bp = Blueprint("settings", __name__)

@settings_bp.route("/settings", methods=["GET", "POST"])
def settings():

    if request.method == "POST":
        print("Settings Saved Successfully!")
        return redirect(url_for("settings.settings"))

    return render_template("settings/settings.html")