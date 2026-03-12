from services.tools import report_issue_tool, check_status_tool
from services.status_complaint import extract_complaint_id


def route_intent(intent, query, user_id, vector_store):

    if intent in ["report_issue", "troubleshoot"]:

        return report_issue_tool(query, user_id, vector_store)

    elif intent == "check_complaint_status":

        complaint_id = extract_complaint_id(query)

        if complaint_id is None:
            return "Please provide a valid complaint ID."

        return check_status_tool(complaint_id)

    else:

        return "Sorry, I didn't understand your request."