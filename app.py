import streamlit as st
import requests

st.title("Coding Assistant")

API_URL = "http://127.0.0.1:8000/generate"

user_input = st.text_area("Enter your coding question:")

if st.button("Generate Answer"):
    with st.spinner("Thinking..."):
        response = requests.post(API_URL, json={"prompt": user_input})

        if response.status_code == 200:
            result = response.json()["response"]
            st.success(result)
        else:
            st.error("Backend error!")
