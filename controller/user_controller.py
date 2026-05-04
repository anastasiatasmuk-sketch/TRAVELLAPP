from flask import Blueprint, request, jsonify
from services.user_service import UserService
from repository.user_repository import UserRepository

user_bp = Blueprint("user", __name__)
user_service = UserService(UserRepository())

@user_bp.route("/register", methods=["POST"])
def register_user():
    data = request.json
    try:
        user_service.register_user(data)
        return jsonify({"message": "User registered"})
    except Exception as e:
        return jsonify({"error": str(e)}), 400

@user_bp.route("/login", methods=["POST"])
def login_user():
    data = request.json
    try:
        user_service.login_user(data["email"], data["password"])
        return jsonify({"message": "User logged in"})
    except Exception as e:
        return jsonify({"error": str(e)}), 400

@user_bp.route("/logout")
def logout_user():
    user_service.logout_user(user_id=1)
    return jsonify({"message": "User logged out"})