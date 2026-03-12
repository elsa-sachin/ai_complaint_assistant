from uuid import uuid4
from pymongo import MongoClient
from database.mongo import get_database
from datetime import datetime


def troubleshoot_logs(attempted_steps,complaint_id):

    db = get_database() 
    tb_logs = db["troubleshoot_logs"]

    if attempted_steps:
   

        progress_id = "PR-"+str(uuid4())[:6]

        tb_log = {
        "progress_id":progress_id,
        "complaint_id":complaint_id,
        "steps":attempted_steps,
        "completed":True,
        "created_at":datetime.now()

        }
    tb_logs.insert_one(tb_log)
    return None