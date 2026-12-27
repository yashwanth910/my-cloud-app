import streamlit as st

st.title("Welcome to My Cloud App")

with st.form("greeting_form"):
    name = st.text_input("Enter your name")
    submitted = st.form_submit_button("Submit")

if submitted:
    if name.strip():
        st.success(f"Hello, {name.strip()}!")
    else:
        st.warning("Please enter your name.")
