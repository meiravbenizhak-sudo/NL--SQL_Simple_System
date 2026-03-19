import streamlit as st
import requests

API = "http://localhost:8000/ask"

st.title("LLM SQL Analyst")

question = st.text_input("Ask about the database")

if st.button("Run"):
    try:
        r = requests.post(API, json={"query": question})
        r.raise_for_status()
        st.write(r.json()["result"])
    except requests.exceptions.ConnectionError:
        st.error("Cannot connect to the API. Is the FastAPI server running? (`uvicorn app.main:app --reload`)")
    except Exception as e:
        st.error(f"Error: {e}")