import streamlit as st

st.title("AI Public Health Chatbot")

question = st.text_input("Ask a health question")

if question:
    st.write("You asked:", question)

st.warning("Educational purposes only. Not a substitute for professional medical advice.")
