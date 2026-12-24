import streamlit as st
from bot import getResponseofBot

st.title("Vector: Cafe Chatbot (Demo)")

name = st.text_input("Enter your name")
if name:
    st.write("Hello", name)

question = st.chat_input("Ask your question")
if question:
    st.chat_message("user").write(question)
    st.chat_message("assistant").text(getResponseofBot(question))
