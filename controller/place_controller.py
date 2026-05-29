from flask import Blueprint, render_template, request, current_app

place_bp = Blueprint("place", __name__)

@place_bp.route("/", methods=["GET"])
def get_places():
    repo = current_app.container.place_repo
    
    season = request.args.get("season")
    max_budget = request.args.get("budget")
    family = request.args.get("family_friendly")

    mongo_filters = {}
    
    season_mapping = {
        "зима": "winter", "літо": "summer", "весна": "spring", "осінь": "autumn"
    }
    
    if season and season != "all":
        search_season = season.strip().lower()
        mongo_filters["season"] = season_mapping.get(search_season, search_season)
        
    if max_budget:
        try:
            mongo_filters["budget_min"] = {"$lte": int(max_budget)}
        except ValueError:
            pass
            
    if family == "true":
        mongo_filters["family_friendly"] = True

    places = repo.get_all(filters=mongo_filters)
    return render_template("trips.html", places=places)

@place_bp.route("/places/<place_id>", methods=["GET"])
def get_place_detail(place_id):
    # Отримуємо репозиторії з контейнера
    repo = current_app.container.place_repo
    review_repo = current_app.container.review_repo # Додаємо репозиторій відгуків
    
    place = repo.get_by_id(place_id)
    
    if not place:
        return "Подорож не знайдено", 404
        
    # Отримуємо відгуки за іменем місця
    # Припускаємо, що у об'єкта place є поле 'name'
    reviews = review_repo.get_by_place(place.name)
    
    return render_template("place_detail.html", place=place, reviews=reviews)