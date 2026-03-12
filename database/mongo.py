from pymongo import MongoClient


def get_database():
    client = MongoClient("mongodb://localhost:27017/")
    db = client["ai_complaint_db"]

    return db