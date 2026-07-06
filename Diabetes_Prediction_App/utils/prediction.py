import joblib
import pandas as pd

# Load trained model
model = joblib.load("model/diabetes_model.pkl")

def predict_diabetes(
    pregnancies,
    glucose,
    blood_pressure,
    skin_thickness,
    insulin,
    bmi,
    diabetes_pedigree_function,
    age
):

    data = pd.DataFrame([{
    "Pregnancies": pregnancies,
    "Glucose": glucose,
    "BloodPressure": blood_pressure,
    "SkinThickness": skin_thickness,
    "Insulin": insulin,
    "BMI": bmi,
    "DiabetesPedigreeFunction": diabetes_pedigree_function,
    "Age": age
    }])

    prediction = model.predict(data)[0]
    probability = model.predict_proba(data)[0]

    confidence = max(probability) * 100

    if prediction == 1:
        result = "Positive"
    else:
        result = "Negative"

    return result, round(confidence, 2)