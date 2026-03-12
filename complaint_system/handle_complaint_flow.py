from services.status_complaint import get_complaint_status



def complaint_flow(complaint_id):

    complaint = get_complaint_status(complaint_id)   # returning the status and issue with respc to complaint_id

    if complaint:

        status, issue = complaint

        return f"""
Complaint Details

Issue: {issue}
Status: {status}
"""

    else:

        return "Complaint not found."






# def complaint_flow():
#     complaint_id = input("Please enter your complaint ID: ")

#     status,issue = get_complaint_status(complaint_id)
#     complaint = get_complaint_status(complaint_id)

#     if complaint:
#         print("\nComplaint Details:")
#         print(f"Issue: {issue}")
#         print(f"Status: {status}")
#     else:
#         print("Complaint not found.")