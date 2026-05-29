from flask import Blueprint, render_template, request, current_app, redirect, url_for, session

favorites_bp = Blueprint("favorites", __name__)

@favorites_bp.route("/favorites", methods=["GET"])
def show_favorites():
    # БУЛО: user_id = "test_user_id"
    # СТАЛО: беремо справжній ID того, хто залогінився
    user_id = session.get("user_id") 
    
    if not user_id:
        return redirect(url_for("user.login_user"))
    
    favorites_service = current_app.container.favorites_service
    favorite_places = favorites_service.get_user_favorites(user_id)
    
    return render_template("favorites.html", places=favorite_places)

@favorites_bp.route("/places/favorite/add", methods=["POST"])
def add_to_favorites():
    # 1. Отримуємо ID туру з форми
    place_id = request.form.get("place_id")
    
    # БУЛО: user_id = "test_user_id"
    # СТАЛО: беремо справжній ID
    user_id = session.get("user_id") 
    
    # 2. Викликаємо сервіс, тільки якщо користувач залогінений
    if user_id and place_id:
        favorites_service = current_app.container.favorites_service
        favorites_service.add_to_favorites(user_id, place_id)

    return redirect("/")