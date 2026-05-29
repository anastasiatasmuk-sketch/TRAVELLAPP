from repository.interfaces.activity_repository_interface import IActivityRepository

class ActivityRepository(IActivityRepository):
    def __init__(self, db):
        self.collection = db["activity"]

    def get_all(self):
        return [Activity.from_dict(doc) for doc in self.collection.find()]

    def get_by_category(self, category):
        return [Activity.from_dict(doc) for doc in self.collection.find({"category": category})]

    def create(self, activity):
        result = self.collection.insert_one(activity.to_dict())
        return str(result.inserted_id)