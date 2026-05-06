import streamlit as st

def chat_box(history):
    for msg in history:
        st.write(f"🧠 {msg}")
