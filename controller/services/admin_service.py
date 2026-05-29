from controller.services.interfaces.admin_service_interface import IAdminService
from repository.admin_repository import AdminRepository
from repository.interfaces.admin_repository_interface import IAdminRepository
from repository.interfaces.place_repository_interface import IPlaceRepository
from repository.place_repository import PlaceRepository
from domain.models.place import Place

class AdminService (IAdminService):
    def __init__(self, admin_repo: IAdminRepository, place_repo: IPlaceRepository): 
        self.admin_repo = admin_repo
        self.place_repo = place_repo

    def login(self, login_name, password):
        return self.admin_repo.validate(login_name, password)

    def create_trip(self, trip_data):
        trip = Place(**trip_data)
        self.place_repo.create(trip)
        return trip

    def update_place(self, place_id, place_data):
        self.place_repo.update(place_id, place_data)
        return True

    def delete_place(self, place_id):
        self.place_repo.delete(place_id)
        return True

    def get_all_places(self):
        return self.place_repo.get_all()