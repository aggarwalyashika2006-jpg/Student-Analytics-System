import streamlit as st
import joblib
import pandas as pd

st.title("📊 Student Analytics Dashboard")

model = joblib.load("models/model.pkl")

study = st.slider("Study Time", 1, 12, 5)
attendance = st.slider("Attendance Rate", 40, 100, 70)
past = st.slider("Past Scores", 35, 100, 60)
screen = st.slider("Screen Time", 1, 8, 3)

if st.button("Analyze"):
    df = pd.DataFrame({
        "study_time": [study],
        "attendance_rate": [attendance],
        "past_scores": [past],
        "screen_time": [screen]
    })

    result = model.predict(df)[0]

    st.write("Predicted Result:", result)

    if result > 75:
        st.success("High Performance")
    elif result > 50:
        st.warning("Moderate Performance")
    else:
        st.error("Low Performance")