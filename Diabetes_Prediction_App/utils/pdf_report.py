from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

def generate_pdf(
    patient_name,
    age,
    gender,
    pregnancies,
    glucose,
    blood_pressure,
    skin_thickness,
    insulin,
    bmi,
    pedigree,
    prediction,
    confidence,
    filename
):

    styles = getSampleStyleSheet()

    pdf = SimpleDocTemplate(filename)

    elements = []

    elements.append(
        Paragraph("<b>Diabetes Prediction Report</b>", styles["Title"])
    )

    elements.append(Spacer(1,20))

    elements.append(Paragraph(f"<b>Patient Name:</b> {patient_name}", styles["BodyText"]))
    elements.append(Paragraph(f"<b>Gender:</b> {gender}", styles["BodyText"]))
    elements.append(Paragraph(f"<b>Age:</b> {age}", styles["BodyText"]))

    elements.append(Spacer(1,15))

    elements.append(Paragraph("<b>Medical Details</b>", styles["Heading2"]))

    elements.append(Paragraph(f"Pregnancies : {pregnancies}", styles["BodyText"]))
    elements.append(Paragraph(f"Glucose : {glucose}", styles["BodyText"]))
    elements.append(Paragraph(f"Blood Pressure : {blood_pressure}", styles["BodyText"]))
    elements.append(Paragraph(f"Skin Thickness : {skin_thickness}", styles["BodyText"]))
    elements.append(Paragraph(f"Insulin : {insulin}", styles["BodyText"]))
    elements.append(Paragraph(f"BMI : {bmi}", styles["BodyText"]))
    elements.append(Paragraph(f"Diabetes Pedigree : {pedigree}", styles["BodyText"]))

    elements.append(Spacer(1,20))

    elements.append(Paragraph("<b>Prediction Result</b>", styles["Heading2"]))

    elements.append(
        Paragraph(
            f"<b>{prediction}</b>",
            styles["BodyText"]
        )
    )

    elements.append(
        Paragraph(
            f"Confidence : {confidence:.2f}%",
            styles["BodyText"]
        )
    )

    elements.append(Spacer(1,30))

    elements.append(
        Paragraph(
            "Developed By : Aaruni Sahu",
            styles["BodyText"]
        )
    )

    pdf.build(elements)