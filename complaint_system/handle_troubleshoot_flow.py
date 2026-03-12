from rag.appliance_detector import detect_appliance
from rag.llm import generate_response
from services.complaint_services import register_complaint
from services.troubleshoot_logs_services import troubleshoot_logs
from services.chat_memory import save_message


def troubleshoot_flow(query, user_id, vector_store, appliance=None):

    # Step 1: Detect appliance if not provided
    if appliance is None:
        appliance = detect_appliance(query)

    # If appliance still unknown → ask user
    if appliance is None:

        return {
            "status": "need_appliance",
            "message": "Which appliance are you referring to?",
            "options": [
                "Television (TV)",
                "Washing Machine",
                "Air Conditioner (AC)",
                "Refrigerator"
            ]
        }

    # Step 2: Query Augmentation
    search_query = f"{appliance} {query}"

    # Step 3: Retrieve troubleshooting chunks
    results = vector_store.similarity_search(
        search_query,
        k=10,
        filter={"appliance": appliance}
    )

    context = "\n\n".join([doc.page_content for doc in results])

    # Step 4: Generate troubleshooting steps from LLM
    response = generate_response(context, query)

    # Convert response into steps
    response = generate_response(context, query)

# Convert response into steps
    if isinstance(response, list):
        steps = response
    else:
        steps = [step.strip() for step in response.split("\n") if step.strip()]

    # Save steps to chat memory
    for step in steps:
        save_message(user_id, "assistant", step)

    # Return steps to UI
    return {
        "status": "troubleshoot",
        "appliance": appliance,
        "steps": steps
    }