import joblib
import pandas as pd

# Load the trained model
model = joblib.load("student_model.pkl")

# Get input from user
study_hours = float(input("Study Hours: "))
attendance = float(input("Attendance: "))
previous_marks = float(input("Previous Marks: "))
sleep_hours = float(input("Sleep Hours: "))

# Create input with column names
new_student = pd.DataFrame({
    "StudyHours": [study_hours],
    "Attendance": [attendance],
    "PreviousMarks": [previous_marks],
    "SleepHours": [sleep_hours]
})

# Predict
prediction = model.predict(new_student)

print(f"\nPredicted Final Marks: {prediction[0]:.2f}")