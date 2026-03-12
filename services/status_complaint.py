from database.mongo import get_database
import re

def get_complaint_status(complaint_id):
     
    db = get_database()
    complaints_collection = db["complaints"]
    
    complaint = complaints_collection.find_one({"complaint_id": complaint_id})
   

    if complaint:
        return complaint.get("status", "Status not available"),complaint.get("issue")

    return None


def extract_complaint_id(query):

    match = re.search(r"CMP-\w+", query)

    if match:
        return match.group()

    return None
