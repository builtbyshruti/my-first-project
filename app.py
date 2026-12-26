import streamlit as st
from bot import getResponseofBot

st.title("Vector: Cafe Chatbot (Demo)")
st.info("Demo bot: menu, timings, offers, wifi, payment aur booking ke baare mein English mein poochiye.")
st.link_button("Give feedback", "https://docs.google.com/forms/d/e/1FAIpQLScJo6jUMwc6VbEqA0HlyRDBzrfK0OeVisff7giPLsvBrLb5RQ/viewform?usp=header")
name = st.text_input("Enter your name")
if name:
    st.write("Hello", name)

question = st.chat_input("Ask your question")
if question:
    st.chat_message("user").write(question)
    st.chat_message("assistant").text(getResponseofBot(question))
