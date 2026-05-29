from flask import Flask
from container import Container

from controller.admin_controller import admin_bp
from controller.place_controller import place_bp
from controller.user_controller import user_bp
from controller.booking_controller import booking_bp
from controller.review_controller import review_bp
from controller.favorites_controller import favorites_bp
from controller.trip_controller import trip_bp


def create_app():

    app = Flask(__name__)
    app.secret_key = "qfqogn2g0gn"

    container = Container()
    3 #container.register_all()


    app.container = container

    app.register_blueprint(place_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(user_bp)
    app.register_blueprint(booking_bp)
    app.register_blueprint(review_bp)
    app.register_blueprint(favorites_bp)
    app.register_blueprint(trip_bp)
    
    return app


if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)