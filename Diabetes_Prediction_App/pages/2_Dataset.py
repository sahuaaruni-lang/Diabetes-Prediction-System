import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Dataset", page_icon="📊")

st.title("📊 Diabetes Dataset Analysis")

# -----------------------------
# Load Dataset
# -----------------------------
df = pd.read_csv("data/diabetes.csv")

# -----------------------------
# Basic Information
# -----------------------------

st.subheader("Dataset Preview")

st.dataframe(df.head(10), use_container_width=True)

st.divider()

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Rows", df.shape[0])

with col2:
    st.metric("Columns", df.shape[1])

with col3:
    st.metric("Features", len(df.columns)-1)

st.divider()

# -----------------------------
# Dataset Description
# -----------------------------

st.subheader("Statistical Summary")

st.dataframe(df.describe(), use_container_width=True)

st.divider()

# -----------------------------
# Missing Values
# -----------------------------

st.subheader("Missing Values")

missing = df.isnull().sum()

st.table(missing)

st.divider()

# -----------------------------
# Outcome Distribution
# -----------------------------

st.subheader("Diabetes Distribution")

counts = df["Outcome"].value_counts()

fig, ax = plt.subplots()

ax.bar(
    ["Negative", "Positive"],
    counts,
)

ax.set_ylabel("Patients")

st.pyplot(fig)

st.divider()

# -----------------------------
# Glucose Distribution
# -----------------------------

st.subheader("Glucose Distribution")

fig, ax = plt.subplots()

ax.hist(
    df["Glucose"],
    bins=20
)

ax.set_xlabel("Glucose")

ax.set_ylabel("Frequency")

st.pyplot(fig)

st.divider()

# -----------------------------
# BMI Distribution
# -----------------------------

st.subheader("BMI Distribution")

fig, ax = plt.subplots()

ax.hist(
    df["BMI"],
    bins=20
)

ax.set_xlabel("BMI")

ax.set_ylabel("Frequency")

st.pyplot(fig)

st.divider()

# -----------------------------
# Age Distribution
# -----------------------------

st.subheader("Age Distribution")

fig, ax = plt.subplots()

ax.hist(
    df["Age"],
    bins=20
)

ax.set_xlabel("Age")

ax.set_ylabel("Frequency")

st.pyplot(fig)

st.divider()

# -----------------------------
# Correlation
# -----------------------------

st.subheader("Correlation Matrix")

corr = df.corr(numeric_only=True)

st.dataframe(corr, use_container_width=True)

st.divider()

# -----------------------------
# Feature Selection
# -----------------------------

st.subheader("Explore Any Feature")

feature = st.selectbox(
    "Select Feature",
    df.columns[:-1]
)

fig, ax = plt.subplots()

ax.hist(df[feature], bins=20)

ax.set_title(feature)

st.pyplot(fig)