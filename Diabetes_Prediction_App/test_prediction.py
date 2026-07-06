from utils.prediction import predict_diabetes

result, confidence = predict_diabetes(
    pregnancies=6,
    glucose=148,
    blood_pressure=72,
    skin_thickness=35,
    insulin=0,
    bmi=33.6,
    diabetes_pedigree_function=0.627,
    age=50
)

print(result)
print(confidence)