import streamlit as st
import pandas as pd
import joblib

# Load trained model
model = joblib.load("student_model.pkl")

# Page title
st.title("🎓 Student Performance Predictor")

# Input fields
study_hours = st.number_input("Study Hours", min_value=0.0, max_value=24.0, value=5.0)
attendance = st.number_input("Attendance (%)", min_value=0.0, max_value=100.0, value=75.0)
previous_marks = st.number_input("Previous Marks", min_value=0.0, max_value=100.0, value=60.0)
sleep_hours = st.number_input("Sleep Hours", min_value=0.0, max_value=24.0, value=7.0)

# Predict button
if st.button("Predict Final Marks"):

    new_student = pd.DataFrame({
        "StudyHours": [study_hours],
        "Attendance": [attendance],
        "PreviousMarks": [previous_marks],
        "SleepHours": [sleep_hours]
    })

    prediction = model.predict(new_student)

    st.success(f"Predicted Final Marks: {prediction[0]:.2f}")