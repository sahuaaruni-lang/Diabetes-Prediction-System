import streamlit as st

st.set_page_config(
    page_title="About",
    page_icon="ℹ️"
)

st.title("ℹ️ About Diabetes Prediction App")

st.markdown("""
## 📌 Project Description

The **Diabetes Prediction App** is a Machine Learning based web application
that predicts whether a person is likely to have diabetes based on medical
parameters provided by the user.

The prediction model has been trained using the **PIMA Indians Diabetes Dataset**
and is deployed using **Streamlit**.

---

## 🚀 Features

- 🩺 Diabetes Prediction
- 📊 Dataset Overview
- 📈 Model Performance Analysis
- 📋 Feature Importance
- 🎨 Simple & User-Friendly Interface

---

## 🛠 Technologies Used

- Python
- Streamlit
- Scikit-learn
- Pandas
- NumPy
- Matplotlib
- Joblib

---

## 🤖 Machine Learning Algorithm

**Random Forest Classifier**

---

## 👨‍💻 Developed By

### Aaruni Sahu
""")