# login.py
import streamlit as st
from db_connector import find_user, add_user

def login():
    st.title("🔐 Login")

    # Login form
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        user = find_user(username)
        if user and user["password"] == password:
            st.session_state["logged_in"] = True
            st.session_state["username"] = username
            st.success(f"Login successful! Welcome {username}")
            st.experimental_rerun()  # Streamlit >=1.27
        else:
            st.error("Invalid username or password")

    # Optional: Signup form
    with st.expander("Sign up"):
        new_username = st.text_input("New username")
        new_password = st.text_input("New password", type="password")
        if st.button("Sign up"):
            if find_user(new_username):
                st.error("Username already exists")
            else:
                add_user(new_username, new_password)
                st.success("User created successfully!")
