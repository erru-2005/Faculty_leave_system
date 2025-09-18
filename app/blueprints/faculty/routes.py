from flask import render_template
from . import faculty_bp

@faculty_bp.get("/")
def home():
    return render_template("faculty/home.html")
