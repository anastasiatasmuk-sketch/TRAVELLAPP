from flask import Blueprint, request, render_template, redirect, url_for, session, flash, current_app, make_response

user_bp = Blueprint("user", __name__)

def get_user_service():
    return current_app.container.user_service

@user_bp.route("/register", methods=["GET", "POST"])
def register_user():
    if request.method == "POST":
        data = {
            "name": request.form.get("name"),
            "email": request.form.get("email"),
            "password": request.form.get("password")
        }
        try:
            user_service = get_user_service()
            user_service.register_user(data)
            flash("Реєстрація успішна! Тепер ви можете увійти.", "success")
            return redirect(url_for("user.login_user"))
        except Exception as e:
            flash(str(e), "danger")
            return render_template("register.html")
    return render_template("register.html")

@user_bp.route("/login", methods=["GET", "POST"])
def login_user():
    if request.method == "POST":
        email = request.form.get("email")
        password = request.form.get("password")
        try:
            user_service = get_user_service()
            user = user_service.login_user(email, password)
            
            # 1. Примусово видаляємо попередню сесію
            session.clear()
            
            # 2. Оновлюємо дані користувача
            user_id = str(user.get("_id")) if isinstance(user, dict) else str(user.id)
            user_name = user.get("name") if isinstance(user, dict) else user.name
            
            session["user_id"] = user_id
            session["user_name"] = user_name
            session.permanent = True # Допомагає Flask коректно зберігати сесію
                
            if email == "anastasia.tasmuk@gmail.com":
                session["admin_logged_in"] = True
                session["admin_login"] = email
                return redirect(url_for("admin.panel"))
            
            flash("Ви успішно увійшли!", "success")
            return redirect(url_for("place.get_places"))
            
        except Exception as e:
            flash(str(e), "danger")
            return render_template("admin/login.html")
            
    return render_template("admin/login.html")

@user_bp.route("/logout")
def logout_user():
    # Створюємо відповідь, яка одночасно очищає сесію і видаляє куки браузера
    response = make_response(redirect(url_for("place.get_places")))
    session.clear()
    response.set_cookie('session', '', expires=0, path='/')
    flash("Ви вийшли з акаунта", "info")
    return response