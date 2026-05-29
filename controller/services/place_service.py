from repository.interfaces.place_repository_interface import IPlaceRepository
from repository.place_repository import PlaceRepository
from domain.models.place import Place
from services.interfaces.place_service_interface import IPlaceService  

class PlaceService(IPlaceService): 

    def __init__(self, place_repo: IPlaceRepository): 
        self.place_repo = place_repo

    def get_all_places(self):
        return self.place_repo.get_all()

    def get_place(self, place_id):
        return self.place_repo.get_by_id(place_id)

    def search_places(self, query):
        return self.place_repo.search(query)

    def get_popular_places(self):
        return self.place_repo.get_popular()