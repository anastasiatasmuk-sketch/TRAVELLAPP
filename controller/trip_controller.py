from flask import Blueprint, request, jsonify, current_app

trip_bp = Blueprint("trip", __name__)

@trip_bp.route("/trips/create", methods=["POST"])
def create_trip():
    # Отримуємо сервіс з контейнера
    trip_service = current_app.container.trip_service
    data = request.json
    trip_service.create_trip(data)
    return jsonify({"message": "Trip created"})

@trip_bp.route("/trips/update/<trip_id>", methods=["PUT"])
def update_trip(trip_id):
    # Отримуємо сервіс з контейнера
    trip_service = current_app.container.trip_service
    data = request.json
    trip_service.update_trip(trip_id, data)
    return jsonify({"message": f"Trip {trip_id} updated"})

@trip_bp.route("/trips/delete/<trip_id>", methods=["DELETE"])
def delete_trip(trip_id):
    # Отримуємо сервіс з контейнера
    trip_service = current_app.container.trip_service
    trip_service.delete_trip(trip_id)
    return jsonify({"message": f"Trip {trip_id} deleted"})