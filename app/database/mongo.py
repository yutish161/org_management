from pymongo import MongoClient

MONGO_URI = "mongodb://localhost:27017"  # Change if needed
client = MongoClient(MONGO_URI)

# Master database to store organization metadata
master_db = client["master_db"]
