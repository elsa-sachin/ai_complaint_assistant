import streamlit as st

from rag.loader import load_and_split_documents
from rag.embedder import get_embedding_model
from rag.vector_store import create_vector_store

from services.router import route_intent
from services.intent_detector import detect_intent
from services.user_services import register_user
from services.complaint_services import register_complaint


st.set_page_config(page_title="AI Appliance Assistant", layout="wide")

st.title("AI Appliance Support Assistant")
st.write("Describe your appliance issue and I will help you troubleshoot.")


# -------------------------------------------------
# USER REGISTRATION
# -------------------------------------------------

with st.form("user_form"):

    name = st.text_input("Enter your name")
    phone = st.text_input("Enter your phone number")
    email = st.text_input("Enter your email")

    submitted = st.form_submit_button("Start Chat")

    if submitted:

        if name.strip() and phone.strip() and email.strip():

            st.session_state.user_id = register_user(name, phone, email)

            st.success("Registration successful!")

            st.rerun()

        else:
            st.warning("Please fill all details.")


if "user_id" not in st.session_state:
    st.info("Please enter your details to start chatting.")
    st.stop()


# -------------------------------------------------
# LOAD RAG SYSTEM
# -------------------------------------------------

@st.cache_resource
def load_system():

    file_path = "data/Appliance_Troubleshooting_Knowledge_Base.md"

    chunks = load_and_split_documents(file_path)
    embeddings = get_embedding_model()
    vector_store = create_vector_store(chunks, embeddings)

    return vector_store


vector_store = load_system()


# -------------------------------------------------
# SESSION STATE
# -------------------------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

if "pending_query" not in st.session_state:
    st.session_state.pending_query = None

if "appliance_options" not in st.session_state:
    st.session_state.appliance_options = None

if "troubleshoot_state" not in st.session_state:
    st.session_state.troubleshoot_state = None


# -------------------------------------------------
# DISPLAY CHAT HISTORY
# -------------------------------------------------

for msg in st.session_state.messages:

    with st.chat_message(msg["role"]):
        st.write(msg["content"])


# -------------------------------------------------
# USER INPUT
# -------------------------------------------------

query = st.chat_input("Ask me about your appliance issue")

if query:

    st.session_state.messages.append({
        "role": "user",
        "content": query
    })

    intent = detect_intent(query)

    with st.spinner("Analyzing your issue..."):

        result = route_intent(
            intent,
            query,
            st.session_state.user_id,
            vector_store
        )

    if isinstance(result, dict):

        if result["status"] == "need_appliance":

            st.session_state.pending_query = query
            st.session_state.appliance_options = result["options"]

            st.session_state.messages.append({
                "role": "assistant",
                "content": result["message"]
            })

        elif result["status"] == "troubleshoot":

            st.session_state.troubleshoot_state = {
                "steps": result["steps"],
                "current_step": 0,
                "appliance": result["appliance"],
                "query": query
            }

    else:

        st.session_state.messages.append({
            "role": "assistant",
            "content": result
        })

    st.rerun()


# -------------------------------------------------
# APPLIANCE SELECTION
# -------------------------------------------------

if st.session_state.appliance_options:

    cols = st.columns(2)

    for i, appliance in enumerate(st.session_state.appliance_options):

        if cols[i % 2].button(appliance, key=f"app_{i}"):

            # Clear buttons immediately
            st.session_state.appliance_options = None

            st.session_state.messages.append({
                "role": "assistant",
                "content": f"Okay, let's troubleshoot your {appliance}. Follow the steps below."
            })

            new_query = f"{appliance} {st.session_state.pending_query}"

            with st.spinner("Retrieving troubleshooting steps..."):

                result = route_intent(
                    "troubleshoot",
                    new_query,
                    st.session_state.user_id,
                    vector_store
                )

            if isinstance(result, dict) and result.get("status") == "troubleshoot":

                st.session_state.troubleshoot_state = {
                    "steps": result["steps"],
                    "current_step": 0,
                    "appliance": appliance,
                    "query": new_query
                }

            st.session_state.pending_query = None

            st.rerun()


# -------------------------------------------------
# TROUBLESHOOTING STEPS
# -------------------------------------------------

if st.session_state.troubleshoot_state:

    state = st.session_state.troubleshoot_state

    if not state.get("finished"):
        st.divider()

        step = state["steps"][state["current_step"]]

        st.chat_message("assistant").write(
            f"🔧 Step {state['current_step'] + 1}: {step}"
        )

        col1, col2 = st.columns(2)

        if col1.button("Yes, issue resolved"):

            st.session_state.messages.append({
                "role": "assistant",
                "content": "Great! I'm glad your issue is resolved."
            })

            st.session_state.troubleshoot_state = None
            st.rerun()

        if col2.button("No, try next step"):

            st.session_state.troubleshoot_state["current_step"] += 1

            if st.session_state.troubleshoot_state["current_step"] >= len(state["steps"]):
                st.session_state.troubleshoot_state["finished"] = True

            st.rerun()


# -------------------------------------------------
# COMPLAINT REGISTRATION
# -------------------------------------------------

if st.session_state.troubleshoot_state and st.session_state.troubleshoot_state.get("finished"):

    state = st.session_state.troubleshoot_state

    st.chat_message("assistant").write(
        "The issue is still unresolved. Would you like to register a complaint?"
    )

    col1, col2 = st.columns(2)

    if col1.button("Register Complaint"):

        complaint_id = register_complaint(
            state["query"],
            state["appliance"],
            st.session_state.user_id
        )

        st.session_state.messages.append({
            "role": "assistant",
            "content": f"Complaint registered successfully. Your complaint ID is {complaint_id}."
        })

        st.session_state.troubleshoot_state = None
        st.rerun()

    if col2.button("No thanks"):

        st.session_state.messages.append({
            "role": "assistant",
            "content": "Alright. Let me know if you need help with anything else."
        })

        st.session_state.troubleshoot_state = None
        st.rerun()