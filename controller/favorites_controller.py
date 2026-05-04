from flask import Blueprint, request, jsonify
from services.favorites_service import FavoritesService
from repository.favorites_repository import FavoritesRepository

favorites_bp = Blueprint("favorites", __name__)
favorites_service = FavoritesService(FavoritesRepository())

@favorites_bp.route("/favorites/add", methods=["POST"])
def add_to_favorites():
    data = request.json
    favorites_service.add_to_favorites(data["user_id"], data["place_id"])
    return jsonify({"message": "Added to favorites"})

@favorites_bp.route("/favorites/remove/<place_id>", methods=["DELETE"])
def remove_from_favorites(place_id):
    user_id = request.args.get("user_id")
    favorites_service.remove_from_favorites(user_id, place_id)
    return jsonify({"message": "Removed from favorites"})