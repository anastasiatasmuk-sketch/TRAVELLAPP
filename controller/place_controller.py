from flask import Blueprint, render_template, request
from services.place_service import PlaceService
from repository.place_repository import PlaceRepository

place_bp = Blueprint("place", __name__)
place_service = PlaceService(PlaceRepository())

@place_bp.route("/")
def get_places():
    places = place_service.get_all_places()
    return render_template("trips.html", place=places)

@place_bp.route("/place/<place_id>")
def get_place(place_id):
    place = place_service.get_place(place_id)
    return render_template("trips.html", place=place)

@place_bp.route("/places/search")
def search_place():
    query = request.args.get("q")
    places = place_service.search_places(query)
    return render_template("trips.html", place=places)

@place_bp.route("/places/popular")
def popular_places():
    places = place_service.get_popular_places()
    return render_template("trips.html", place=places)