import re
from rag.llm import get_llm


llm = get_llm()

def detect_intent(query):

    query_lower = query.lower()

    # Rule 1: If complaint ID exists → status check
    if re.search(r"CMP-\w+", query):
        return "check_complaint_status"

    # Rule 2: common status keywords
    if "complaint status" in query_lower or "check complaint" in query_lower:
        return "check_complaint_status"

    prompt = f"""
Classify the user request into ONE of these intents:

report_issue
check_complaint_status
general_question

User query: {query}

Return only the intent.
"""

    response = llm.invoke(prompt)

    intent = response.content.strip().lower()

    if "report_issue" in intent:
        return "report_issue"

    if "check_complaint_status" in intent:
        return "check_complaint_status"

    return "general_question"