import streamlit as st

main_page = st.Page(
    page="main.py",
    title="Home Page",
    default=True
)

signin_page = st.Page(
    page="signin.py",
    title="Sign In"
)

signup_page = st.Page(
    page="signup.py",
    title="Sign Up"
)

chatbot_page = st.Page(
    page="chatbot.py",
    title="Chat Bot"
)

all_pages = st.navigation(
    pages=[main_page, signin_page, signup_page, chatbot_page],
    position="top"
)

all_pages.run()