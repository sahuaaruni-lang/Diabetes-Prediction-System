import streamlit as st
from utils.prediction import predict_diabetes
from utils.database import save_prediction
from utils.pdf_report import generate_pdf

st.set_page_config(
    page_title="Diabetes Prediction",
    page_icon="🩺",
    layout="wide"
)

st.title("🩺 Diabetes Prediction System")

st.write("Enter patient details below.")

st.divider()

# -----------------------
# Patient Details
# -----------------------

st.subheader("👤 Patient Information")

colp1, colp2 = st.columns(2)

with colp1:
    patient_name = st.text_input("Patient Name")

with colp2:
    gender = st.selectbox(
        "Gender",
        ["Male", "Female"]
    )

age = st.number_input(
    "Age",
    min_value=1,
    max_value=120,
    value=30
)

st.divider()

# -----------------------
# Medical Inputs
# -----------------------

col1, col2 = st.columns(2)

with col1:

    pregnancies = st.number_input(
        "Pregnancies",
        0,
        20,
        0
    )

    glucose = st.number_input(
        "Glucose",
        0,
        300,
        120
    )

    blood_pressure = st.number_input(
        "Blood Pressure",
        0,
        200,
        70
    )

    skin_thickness = st.number_input(
        "Skin Thickness",
        0,
        100,
        20
    )

with col2:

    insulin = st.number_input(
        "Insulin",
        0,
        900,
        80
    )

    bmi = st.number_input(
        "BMI",
        0.0,
        70.0,
        25.0,
        format="%.1f"
    )

    diabetes_pedigree = st.number_input(
        "Diabetes Pedigree Function",
        0.0,
        3.0,
        0.500,
        format="%.3f"
    )

st.divider()

# -----------------------
# Prediction
# -----------------------

if st.button("🔍 Predict Diabetes", use_container_width=True):

    if patient_name.strip() == "":
        st.warning("Please enter Patient Name.")
        st.stop()

    result, confidence = predict_diabetes(
        pregnancies,
        glucose,
        blood_pressure,
        skin_thickness,
        insulin,
        bmi,
        diabetes_pedigree,
        age
    )

    # Save History
    save_prediction(
        patient_name,
        age,
        gender,
        pregnancies,
        glucose,
        blood_pressure,
        skin_thickness,
        insulin,
        bmi,
        diabetes_pedigree,
        result,
        confidence
    )

    st.divider()

    st.subheader("Prediction Result")

    if result == "Positive":
        st.error("⚠ Patient is likely Diabetic")
    else:
        st.success("✅ Patient is NOT Diabetic")

    st.metric(
        "Confidence",
        f"{confidence:.2f}%"
    )

    st.progress(confidence / 100)

    st.divider()

    st.subheader("Patient Summary")

    st.table({
        "Field": [
            "Patient Name",
            "Gender",
            "Age",
            "Pregnancies",
            "Glucose",
            "Blood Pressure",
            "Skin Thickness",
            "Insulin",
            "BMI",
            "Diabetes Pedigree",
            "Prediction",
            "Confidence"
        ],

        "Value": [
            patient_name,
            gender,
            age,
            pregnancies,
            glucose,
            blood_pressure,
            skin_thickness,
            insulin,
            bmi,
            diabetes_pedigree,
            result,
            f"{confidence:.2f}%"
        ]
    })

    # -----------------------
    # Generate PDF
    # -----------------------

    pdf_name = f"{patient_name}_Report.pdf"

    generate_pdf(
        patient_name,
        age,
        gender,
        pregnancies,
        glucose,
        blood_pressure,
        skin_thickness,
        insulin,
        bmi,
        diabetes_pedigree,
        result,
        confidence,
        pdf_name
    )

    with open(pdf_name, "rb") as file:

        st.download_button(
            label="📄 Download PDF Report",
            data=file,
            file_name=pdf_name,
            mime="application/pdf",
            use_container_width=True
        )