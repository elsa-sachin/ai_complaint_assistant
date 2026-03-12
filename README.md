
# AI Appliance Support Assistant

An AI-powered troubleshooting assistant that helps users diagnose appliance issues through a conversational interface.  
The system uses **Retrieval-Augmented Generation (RAG)** to retrieve troubleshooting knowledge and generate step-by-step guidance using a **local LLM via Ollama**.

If the issue cannot be resolved through troubleshooting, the system automatically registers a complaint and provides a complaint ID for follow-up.

---

# Features

- Conversational AI interface using Streamlit
- Appliance troubleshooting assistant
- Retrieval-Augmented Generation (RAG)
- FAISS vector database for semantic search
- Local LLM inference using Ollama
- Step-by-step troubleshooting workflow
- Complaint registration if issue remains unresolved
- User registration system
- Modular tool-based architecture

---

# System Architecture

User Query  
↓  
Intent Detection  
↓  
Router  
↓  
Troubleshoot Flow  
↓  
FAISS Vector Search (RAG)  
↓  
Retrieve Relevant Knowledge  
↓  
LLM (Ollama - phi3:mini)  
↓  
Generate Troubleshooting Steps  
↓  
User Interaction (Step-by-Step Resolution)  
↓  
Complaint Registration (if unresolved)

---

# Tech Stack

**Programming Language**
- Python

**Frameworks & Libraries**
- Streamlit
- LangChain
- FAISS
- Ollama

**Database**
- MongoDB

**AI Components**
- Local LLM (phi3:mini via Ollama)
- Vector Embeddings (Ollama embeddings)
- Retrieval-Augmented Generation (RAG)

---

# Project Structure

```
ai-appliance-support-assistant
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── rag/
│   ├── loader.py
│   ├── embedder.py
│   ├── vector_store.py
│   ├── llm.py
│   └── troubleshoot_engine.py
│
├── services/
│   ├── router.py
│   ├── tools.py
│   ├── intent_detector.py
│   ├── complaint_services.py
│   ├── user_services.py
│   └── chat_memory.py
│
├── complaint_system/
│   └── handle_troubleshoot_flow.py
│
├── database/
│   └── mongo.py
│
└── data/
    └── Appliance_Troubleshooting_Knowledge_Base.md
```

---

# How It Works

1. User describes an appliance issue.
2. The system detects the **user intent**.
3. The router directs the request to the **troubleshooting flow**.
4. The knowledge base is searched using **FAISS vector similarity search**.
5. Relevant troubleshooting information is retrieved.
6. The **LLM generates step-by-step troubleshooting instructions**.
7. The user follows the steps interactively.
8. If the issue remains unresolved, the assistant **registers a complaint**.

---

# Example Interaction

User:
"There is leakage."

Assistant:
"Which appliance are you referring to?"

User selects: Washing Machine

Assistant:
Step 1: Check if the drain hose is properly connected.

User: No

Assistant:
Step 2: Inspect the water inlet valve for leakage.

If unresolved:
"The issue is still unresolved. Would you like to register a complaint?"

Complaint registered successfully with a complaint ID.

---

# Running the Project

## 1. Install Dependencies

pip install -r requirements.txt

## 2. Start Ollama

ollama run phi3:mini

## 3. Run the Application

streamlit run app.py

The application will start in your browser.

---

# Future Improvements

- Hybrid search (vector + keyword retrieval)
- LangChain agents for dynamic tool selection
- Technician assignment system
- Complaint tracking dashboard
- Production deployment with FastAPI
- Multi-appliance troubleshooting datasets

---

# Author

Elsamaria Sachin
