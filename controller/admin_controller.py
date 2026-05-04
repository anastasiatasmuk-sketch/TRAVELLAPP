from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from repository.admin_repository import AdminRepository
from repository.place_repository import PlaceRepository 
from domain.models.place import Place

admin_bp = Blueprint("admin", __name__, url_prefix="/admin")


def require_admin():
    if not session.get("admin_logged_in"):
        return redirect(url_for("admin.login"))
    return None


@admin_bp.route("/login", methods=["GET"])
def login():
    return render_template("admin/login.html")


@admin_bp.route("/login", methods=["POST"])
def login_post():
    login_name = request.form.get("login", "").strip()
    password = request.form.get("password", "")
    if AdminRepository.validate(login_name, password):
        session["admin_logged_in"] = True
        session["admin_login"] = login_name
        return redirect(url_for("admin.panel"))
    flash("Invalid login or password.")
    return redirect(url_for("admin.login"))


@admin_bp.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("admin.login"))


@admin_bp.route("/", methods=["GET"])
def panel():
    redir = require_admin()
    if redir is not None:
        return redir
    trips = PlaceRepository.get_all()
    return render_template("admin/admin_places.html", trips=trips)


@admin_bp.route("/", methods=["POST"])
def create_trip():
    redir = require_admin()
    if redir is not None:
        return redir
    destination = request.form["destination"]
    price = int(request.form["price"])
    start_date = request.form["start_date"]
    end_date = request.form["end_date"]
    description = request.form["description"]

    trip = Place(destination, price, start_date, end_date, description)
    PlaceRepository.create(trip)
    return redirect(url_for("admin.panel"))

@admin_bp.route("/places", methods=["GET", "POST"])
def places_panel():

    if request.method == "POST":
        PlaceRepository.create(Place.from_dict({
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
        }))

        return redirect(url_for("admin.places_panel"))

    places = PlaceRepository.get_all()
    return render_template("admin/admin_places.html", places=places)


@admin_bp.route("/update_place/<place_id>", methods=["POST"])
def update_place(place_id):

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
    place = Place(**place_data)

    PlaceRepository.update(place_id, place.to_dict())

    return redirect(url_for("admin.places_panel"))


@admin_bp.route("/delete_place/<place_id>", methods=["POST"])
def delete_place(place_id):

    PlaceRepository.delete(place_id)

    return redirect(url_for("admin.places_panel"))