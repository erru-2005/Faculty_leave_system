from flask import render_template, redirect, url_for, request, flash
from flask_login import login_user, logout_user, login_required, current_user
from . import admin_bp
from ...services.auth import find_admin_by_email, verify_password
from ...extensions import login_manager
from ...models.admin_user import AdminUser

@login_manager.user_loader
def load_user(user_id):
    return AdminUser.get_by_id(user_id)

@admin_bp.get("/")
@login_required
def dashboard():
    return render_template("admin/dashboard.html", admin=current_user)

@admin_bp.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("admin.dashboard"))

    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        admin_doc = find_admin_by_email(email)
        if admin_doc and verify_password(password, admin_doc.get("password_hash")):
            user = AdminUser.from_document(admin_doc)
            login_user(user)
            return redirect(url_for("admin.dashboard"))
        flash("Invalid credentials", "danger")

    return render_template("admin/login.html")

@admin_bp.post("/logout")
@login_required
def logout():
    logout_user()
    return redirect(url_for("admin.login"))
