import uuid
from datetime import datetime
from database.mongo import get_database

def register_complaint(issue,appliance,user_id):

    db = get_database()
    complaints = db["complaints"]

    complaint_id = "CMP-"+str(uuid.uuid4())[:8]

    complaint = {
        "complaint_id" : complaint_id,
        "user_id" : user_id,
        "appliance": appliance,
        "issue_description" : issue,
        "status" :"OPEN",
        "created_at": datetime.now()
    }

    complaints.insert_one(complaint)

    return complaint_id

