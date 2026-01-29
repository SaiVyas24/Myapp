import streamlit as st

st.set_page_config(page_title="My Streamlit Site", page_icon="🚀")

st.title("Hello 👋")
st.subheader("My first website using Streamlit")
st.write("Built using only Python in VS Code 💻")

name = st.text_input("Enter your name")
if name:
    st.success(f"Welcome, {name} 🎉")

st.button("Click Me")

