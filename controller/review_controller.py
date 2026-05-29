from flask import Blueprint, request, jsonify, current_app, redirect, url_for

review_bp = Blueprint("review", __name__)

@review_bp.route("/review/add", methods=["POST"])
def add_review():
    review_service = current_app.container.review_service
    
    # Отримуємо дані з форми HTML
    data = request.form.to_dict()
    
    # Додаємо відгук через сервіс
    review_service.add_review(data)
    
    # Повертаємо користувача на сторінку цього туру
    # Ми беремо place_name з даних форми, щоб знати, куди повернутись
    return redirect(url_for('place.get_place_detail', place_id=data.get('place_id')))

@review_bp.route("/review/delete/<review_id>", methods=["POST"]) # Змінив на POST для зручності роботи з формою
def delete_review(review_id):
    review_service = current_app.container.review_service
    review_service.delete_review(review_id)
    return redirect(request.referrer or url_for('place.get_places'))