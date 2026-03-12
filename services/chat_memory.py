from database.mongo import get_database

db = get_database()
collection = db['chat_history']


def save_message(user_id,role,text):
    collection.update_one(
        {"user_id":user_id},
        {"$push" :{"messages":{"role":role,"text":text}}},
        upsert = True
    )


def chat_history(user_id):
    data = collection.find_one({"user_id":user_id})

    if data:
        return data.get("message",[])


    return []