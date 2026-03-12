from complaint_system.handle_complaint_flow import complaint_flow
from services.status_complaint import get_complaint_status
from complaint_system.handle_troubleshoot_flow import troubleshoot_flow


def report_issue_tool(query,user_id,vector_store):
    return troubleshoot_flow(
        query = query,
        user_id = user_id,
        vector_store = vector_store

    )


def check_status_tool(complaint_id):
    return complaint_flow(complaint_id)