import streamlit as st

st.title("🤖 AI Chatbot")

user = st.text_input("You:")

if user:
    user = user.lower()

    if user in ["hello", "hi", "hey"]:
        st.write("Bot: Hello! How can I help you?")
    elif user == "how are you":
        st.write("Bot: I am doing great! Thanks for asking.")
    elif user == "what is your name":
        st.write("Bot: My name is DecodeBot.")
    elif user == "who created you":
        st.write("Bot: I was created using Python.")
    else:
        st.write("Bot: Sorry, I don't understand that yet.")
    