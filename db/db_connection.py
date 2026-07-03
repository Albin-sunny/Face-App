from pymongo import MongoClient
try:
    client = MongoClient("mongodb://localhost:27017/")
    db = client["faceapp_db"]
except Exception as e:
        print("MongoDB connection failed:", e)
        db = None
