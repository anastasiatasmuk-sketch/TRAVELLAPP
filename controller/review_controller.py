from flask import Blueprint, request, jsonify
from services.review_service import ReviewService
from repository.review_repository import ReviewRepository

review_bp = Blueprint("review", __name__)
review_service = ReviewService(ReviewRepository())

@review_bp.route("/review/add", methods=["POST"])
def add_review():
    data = request.json
    review_service.add_review(data)
    return jsonify({"message": "Review added"})

@review_bp.route("/review/delete/<review_id>", methods=["DELETE"])
def delete_review(review_id):
    review_service.delete_review(review_id)
    return jsonify({"message": "Review deleted"})