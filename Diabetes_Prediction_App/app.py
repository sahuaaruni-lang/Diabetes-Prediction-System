import streamlit as st
from utils.database import create_database

create_database()

st.set_page_config(
    page_title="Diabetes Prediction System",
    page_icon="🩺",
    layout="wide"
)

st.title("🩺 Diabetes Prediction System")

st.markdown("""
Welcome to the **Diabetes Prediction Web Application**

Use the sidebar to navigate between pages.

### Features

✔ Diabetes Prediction

✔ Dashboard

✔ Patient History

✔ About Project
""")

st.success("Application Started Successfully")