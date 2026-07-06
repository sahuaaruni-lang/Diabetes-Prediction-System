import streamlit as st
import pandas as pd
import joblib
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
)

st.set_page_config(
    page_title="Model Performance",
    page_icon="📈",
    layout="wide"
)

st.title("📈 Model Performance")

# -----------------------------
# Load Dataset
# -----------------------------

try:
    df = pd.read_csv("data/diabetes.csv")
except Exception as e:
    st.error(f"Dataset Error : {e}")
    st.stop()

# -----------------------------
# Load Model
# -----------------------------

try:
    model = joblib.load("model/diabetes_model.pkl")
except Exception as e:
    st.error(f"Model Loading Error : {e}")
    st.stop()

# -----------------------------
# Prepare Data
# -----------------------------

X = df.drop("Outcome", axis=1)
y = df["Outcome"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)

prediction = model.predict(X_test)

# -----------------------------
# Metrics
# -----------------------------

accuracy = accuracy_score(y_test, prediction)
precision = precision_score(y_test, prediction)
recall = recall_score(y_test, prediction)
f1 = f1_score(y_test, prediction)

st.subheader("📊 Evaluation Metrics")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Accuracy", f"{accuracy*100:.2f}%")
c2.metric("Precision", f"{precision*100:.2f}%")
c3.metric("Recall", f"{recall*100:.2f}%")
c4.metric("F1 Score", f"{f1*100:.2f}%")

st.divider()

# -----------------------------
# Confusion Matrix
# -----------------------------

st.subheader("Confusion Matrix")

cm = confusion_matrix(y_test, prediction)

fig, ax = plt.subplots(figsize=(4,4))

ax.imshow(cm, cmap="Blues")

for i in range(2):
    for j in range(2):
        ax.text(
            j,
            i,
            cm[i, j],
            ha="center",
            va="center",
            fontsize=15,
            color="black"
        )

ax.set_xticks([0,1])
ax.set_yticks([0,1])

ax.set_xticklabels(["Negative","Positive"])
ax.set_yticklabels(["Negative","Positive"])

ax.set_xlabel("Predicted")
ax.set_ylabel("Actual")

st.pyplot(fig)

st.divider()

# -----------------------------
# Feature Importance
# -----------------------------

st.subheader("Feature Importance")

importance = model.feature_importances_

feature_df = pd.DataFrame({
    "Feature": X.columns,
    "Importance": importance
})

feature_df = feature_df.sort_values(
    by="Importance",
    ascending=False
)

st.dataframe(feature_df, use_container_width=True)

fig, ax = plt.subplots(figsize=(8,5))

ax.barh(
    feature_df["Feature"],
    feature_df["Importance"]
)

ax.invert_yaxis()
ax.set_xlabel("Importance")

st.pyplot(fig)

st.divider()

# -----------------------------
# Prediction Distribution
# -----------------------------

st.subheader("Prediction Distribution")

counts = pd.Series(prediction).value_counts()

fig, ax = plt.subplots()

ax.bar(
    ["Negative","Positive"],
    counts.values
)

ax.set_ylabel("Patients")

st.pyplot(fig)

st.divider()

# -----------------------------
# Model Information
# -----------------------------

st.subheader("Model Information")

st.success(f"""
Model : Random Forest Classifier

Dataset Size : {len(df)}

Features : {X.shape[1]}

Training Samples : {len(X_train)}

Testing Samples : {len(X_test)}

Accuracy : {accuracy*100:.2f}%

Class 0 : Non Diabetic

Class 1 : Diabetic
""")