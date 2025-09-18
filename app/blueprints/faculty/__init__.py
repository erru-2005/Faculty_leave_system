from flask import Blueprint

faculty_bp = Blueprint("faculty", __name__, template_folder="../../templates/faculty")

from . import routes  # noqa: E402,F401
