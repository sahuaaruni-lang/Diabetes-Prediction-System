import streamlit as st
import matplotlib.pyplot as plt

from utils.database import (
    total_patients,
    positive_cases,
    negative_cases
)

st.set_page_config(
    page_title="Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Dashboard")

total = total_patients()

positive = positive_cases()

negative = negative_cases()

col1, col2, col3 = st.columns(3)

col1.metric("Total Patients", total)

col2.metric("Positive", positive)

col3.metric("Negative", negative)

st.divider()

fig, ax = plt.subplots()

labels = ["Positive", "Negative"]
sizes = [positive, negative]

if sum(sizes) == 0:
    st.info("No prediction records available yet. Make a prediction first.")
else:
    ax.pie(
        sizes,
        labels=labels,
        autopct="%1.1f%%",
        startangle=90
    )

    ax.axis("equal")

    st.pyplot(fig)

st.divider()

fig2, ax2 = plt.subplots()

ax2.bar(
    labels,
    sizes
)

ax2.set_ylabel("Patients")

st.pyplot(fig2)