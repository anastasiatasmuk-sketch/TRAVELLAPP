from repository.interfaces.country_repository_interface import ICountryRepository

class CountryRepository(ICountryRepository):
    def __init__(self, db):
        self.collection = db["country"]

    def get_all(self):
        return [Country.from_dict(doc) for doc in self.collection.find()]

    def get_by_name(self, name):
        doc = self.collection.find_one({"name": name})
        return Country.from_dict(doc) if doc else None

    def create(self, country):
        result = self.collection.insert_one(country.to_dict())
        return str(result.inserted_id)