import streamlit as st

if "username" not in st.session_state:
    st.session_state.username = None

st.title("💼 Welcome to Career AI")

if st.session_state.username:
    st.subheader(f"Hello, {st.session_state.username}! 👋")
else:
    st.subheader("Welcome Guest 👋")

st.write("Get personalized career guidance from our AI assistant.")

if st.button("Go to ChatBot", use_container_width=True):
        st.switch_page("chatbot.py")


if st.session_state.username:
    if st.button("Ask AI About Your Career", use_container_width=True):
        st.switch_page("chatbot")
