from flask import Blueprint, request, jsonify
from services.booking_service import BookingService
from repository.booking_repository import BookingRepository

booking_bp = Blueprint("booking", __name__)
booking_service = BookingService(BookingRepository())

@booking_bp.route("/book/<trip_id>", methods=["POST"])
def book_trip(trip_id):
    data = request.json
    booking_service.book_trip(trip_id, data["user_id"])
    return jsonify({"message": f"Trip {trip_id} booked"})

@booking_bp.route("/booking/cancel/<booking_id>", methods=["DELETE"])
def cancel_booking(booking_id):
    booking_service.cancel_booking(booking_id)
    return jsonify({"message": "Booking cancelled"})

@booking_bp.route("/booking/user/<user_id>")
def get_user_bookings(user_id):
    bookings = booking_service.get_user_bookings(user_id)
    return jsonify({"bookings": bookings})