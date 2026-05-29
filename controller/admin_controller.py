from flask import Blueprint, request, render_template, redirect, url_for, session, flash, current_app

admin_bp = Blueprint("admin", __name__, url_prefix="/admin")

def get_user_service():
    return current_app.container.user_service

def get_place_service():
    return current_app.container.place_service

def require_admin():
    # Перевіряємо, чи це саме адмін
    if not session.get("admin_logged_in"):
        return redirect(url_for("admin.login"))
    return None

@admin_bp.route("/login", methods=["GET"])
def login():
    return render_template("admin/login.html")

@admin_bp.route("/login", methods=["POST"])
def login_post():
    email = request.form.get("email", "").strip()
    password = request.form.get("password", "")
    
    try:
        user_service = get_user_service()
        # Отримуємо об'єкт користувача
        user = user_service.login_user(email, password)
        
        # ВАЖЛИВО: Очищаємо сесію, щоб уникнути конфліктів "старих" акаунтів
        session.clear()
        
        # Зберігаємо дані адміна
        session["admin_logged_in"] = True
        session["admin_login"] = email
        session["user_id"] = str(user.get("_id") if isinstance(user, dict) else user.id)
        
        flash("Успішний вхід в панель адміністратора!", "success")
        return redirect(url_for("admin.panel"))
        
    except Exception as e:
        flash(f"Помилка входу: {str(e)}", "danger")
        return redirect(url_for("admin.login"))

@admin_bp.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("admin.login"))

@admin_bp.route("/", methods=["GET"])
def panel():
    redir = require_admin()
    if redir: return redir
    
    places = get_place_service().get_all_places()
    return render_template("admin/admin_places.html", places=places)

@admin_bp.route("/places", methods=["GET", "POST"])
def places_panel():
    redir = require_admin()
    if redir: return redir

    place_service = get_place_service()

    if request.method == "POST":
        place_data = {
            "name": request.form["name"],
            "country": request.form["country"],
            "type": request.form["type"],
            "season": request.form["season"],
            "budget_min": int(request.form["budget_min"]),
            "budget_max": int(request.form["budget_max"]),
            "duration_days": int(request.form["duration_days"]),
            "person": int(request.form["person"]),
            "family_friendly": "family_friendly" in request.form,
            "rating": float(request.form["rating"])
        }
        place_service.create_place(place_data)
        return redirect(url_for("admin.places_panel"))

    places = place_service.get_all_places()
    return render_template("admin/admin_places.html", places=places)

@admin_bp.route("/update_place/<place_id>", methods=["POST"])
def update_place(place_id):
    redir = require_admin()
    if redir: return redir

    place_data = {
        "name": request.form["name"],
        "country": request.form["country"],
        "type": request.form["type"],
        "season": request.form["season"],
        "budget_min": int(request.form["budget_min"]),
        "budget_max": int(request.form["budget_max"]),
        "duration_days": int(request.form["duration_days"]),
        "person": int(request.form["person"]),
        "family_friendly": "family_friendly" in request.form,
        "rating": float(request.form["rating"])
    }
    
    get_place_service().update_place(place_id, place_data)
    return redirect(url_for("admin.places_panel"))

@admin_bp.route("/delete_place/<place_id>", methods=["POST"])
def delete_place(place_id):
    redir = require_admin()
    if redir: return redir

    get_place_service().delete_place(place_id)
    return redirect(url_for("admin.places_panel"))