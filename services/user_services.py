from uuid import uuid4
from pymongo import MongoClient
from database.mongo import get_database
from datetime import datetime


def register_user(name,phone,email):

    db = get_database() 
    users = db["users"]

    existing_user = users.find_one({"phone":phone})

    if existing_user :
        return existing_user["user_id"]

    user_id = "USR-"+str(uuid4())[:6]

    user= {
        "user_id":user_id,
        "name": name.upper(),
        "email":email,
        "phone":phone,
        "created_at":datetime.now()

    }
    users.insert_one(user)
    return user_id