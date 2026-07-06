import sqlite3
import pandas as pd
from datetime import datetime

DB_PATH = "database/history.db"


def create_database():

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS history(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            patient_name TEXT,
            age INTEGER,
            gender TEXT,

            pregnancies INTEGER,
            glucose REAL,
            blood_pressure REAL,
            skin_thickness REAL,
            insulin REAL,
            bmi REAL,
            diabetes_pedigree REAL,

            prediction TEXT,
            confidence REAL,

            date_time TEXT
        )
    """)

    conn.commit()
    conn.close()


def save_prediction(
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
        prediction,
        confidence
):

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""

        INSERT INTO history(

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

            prediction,
            confidence,

            date_time

        )

        VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?)

    """, (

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

        prediction,
        confidence,

        datetime.now().strftime("%d-%m-%Y %I:%M %p")

    ))

    conn.commit()
    conn.close()


def get_history():

    conn = sqlite3.connect(DB_PATH)

    df = pd.read_sql_query(

        "SELECT * FROM history ORDER BY id DESC",

        conn

    )

    conn.close()

    return df


def search_patient(name):

    conn = sqlite3.connect(DB_PATH)

    query = """

    SELECT *

    FROM history

    WHERE patient_name LIKE ?

    ORDER BY id DESC

    """

    df = pd.read_sql_query(

        query,

        conn,

        params=(f"%{name}%",)

    )

    conn.close()

    return df


def delete_record(record_id):

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute(

        "DELETE FROM history WHERE id=?",

        (record_id,)

    )

    conn.commit()

    conn.close()


def total_patients():

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute(

        "SELECT COUNT(*) FROM history"

    )

    total = cursor.fetchone()[0]

    conn.close()

    return total


def positive_cases():

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute(

        "SELECT COUNT(*) FROM history WHERE prediction='Positive'"

    )

    total = cursor.fetchone()[0]

    conn.close()

    return total


def negative_cases():

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute(

        "SELECT COUNT(*) FROM history WHERE prediction='Negative'"

    )

    total = cursor.fetchone()[0]

    conn.close()

    return total