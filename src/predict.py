import joblib
import pandas as pd

model = joblib.load("models/model.pkl")

data = pd.DataFrame({
    "study_time": [6],
    "attendance_rate": [80],
    "past_scores": [70],
    "screen_time": [3]
})

print("Prediction:", model.predict(data)[0])