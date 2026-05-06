import streamlit as st

def show_metrics(result):
    st.metric(label="Process Status", value="✅ Completed")
    if "message" in result:
        st.success(result["message"])
