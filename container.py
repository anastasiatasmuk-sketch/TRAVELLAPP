from pymongo import MongoClient

# Імпорти репозиторіїв
from repository.admin_repository import AdminRepository
from repository.place_repository import PlaceRepository
from repository.booking_repository import BookingRepository
from repository.review_repository import ReviewRepository
from repository.user_repository import UserRepository
from repository.country_repository import CountryRepository
from repository.activity_repository import ActivityRepository
from repository.favorites_repository import FavoritesRepository

# Імпорти сервісів
from services.admin_service import AdminService
from services.place_service import PlaceService
from services.booking_service import BookingService
from services.review_service import ReviewService
from services.user_service import UserService
from services.favorites_service import FavoritesService
from services.trip_service import TripService

class Container:
    def __init__(self):
        # 1. Єдине підключення до MongoDB
        self.client = MongoClient("mongodb://localhost:27017/")
        self.db = self.client["travel_app"]

        # 2. Ініціалізація репозиторіїв
        self.place_repo = PlaceRepository(self.db)
        self.booking_repo = BookingRepository(self.db)
        self.review_repo = ReviewRepository(self.db)
        self.user_repo = UserRepository(self.db)
        self.country_repo = CountryRepository(self.db)
        self.activity_repo = ActivityRepository(self.db)
        self.favorites_repo = FavoritesRepository(self.db)
        self.admin_repo = AdminRepository(self.db)

        # 3. Ініціалізація сервісів
        self.place_service = PlaceService(self.place_repo)
        self.booking_service = BookingService(self.booking_repo)
        self.review_service = ReviewService(self.review_repo)
        self.user_service = UserService(self.user_repo)
        
        # ВИПРАВЛЕНО: передаємо і репозиторій обраного, і репозиторій місць
        self.favorites_service = FavoritesService(self.favorites_repo, self.place_repo)
        
        self.trip_service = TripService(self.place_repo)
        self.admin_service = AdminService(self.admin_repo, self.place_repo)

    def register_all(self):
        pass