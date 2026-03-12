
import re
import streamlit as st
from langchain_ollama import ChatOllama

@st.cache_resource
def get_llm():
    llm = ChatOllama(
        model = "phi3:mini",
        temperature=0
    )
    
    return llm



def build_prompt(context,query):

    prompt = f"""
                You are a helpful appliance troubleshooting assistant.

                Use ONLY the information provided in the context below.

                If the solution is not in the context, say you cannot find the answer.



            Context : {context}

            
            User Problem : {query}

            Provide clear troubleshooting steps.

    
"""
    return prompt
    

def generate_response(context,query):

    llm = get_llm()
    prompt = build_prompt(context,query)
    response_text = llm.invoke(prompt)


   # Extract numbered steps
    steps = re.findall(r"\d+\.\s*(.*)", str(response_text.content))
    
    return steps
    