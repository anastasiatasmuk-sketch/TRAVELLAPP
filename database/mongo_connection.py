from pymongo import MongoClient
from pymongo.database import Database
from pymongo.collection import Collection

client: MongoClient = MongoClient(
    "mongodb+srv://travel_app:anastasia15052008@cluster0.oavwt7i.mongodb.net/",
    tls=True
)

db: Database = client["travel_app"]

place_collection: Collection = db["places"]
review_collection: Collection = db["review"]
country_collection: Collection = db["country"]
activity_collection: Collection = db["activity"]
accommodation_collection: Collection = db["AccommodationType"] 