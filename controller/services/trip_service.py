from controller.services.interfaces.trip_service_interface import ITripService
from repository.place_repository import PlaceRepository
from domain.models.place import Place

class TripService (ITripService):
    def __init__(self, place_repo: PlaceRepository):
        self.place_repo = place_repo

    def create_trip(self, trip_data):
        trip = Place(**trip_data)
        return self.place_repo.create(trip)

    def update_trip(self, trip_id, trip_data):
        self.place_repo.update(trip_id, trip_data)
        return True

    def delete_trip(self, trip_id):
        self.place_repo.delete(trip_id)
        return True