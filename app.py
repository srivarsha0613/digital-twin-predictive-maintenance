import streamlit as st
from failure_model import predict_failure
from sentiment_model import predict_sentiment

def analyze_feedback(feedback, sensor_data):
    feedback = feedback.lower()

    air_temp, process_temp, speed, torque, wear = sensor_data

    suggestions = []

    if "overheat" in feedback or "temperature" in feedback:
        if process_temp > 315:
            suggestions.append("High temperature detected → Check cooling system")

    if "vibration" in feedback or "noise" in feedback:
        if torque > 60:
            suggestions.append("High torque may cause vibration → Inspect load")

    if "wear" in feedback:
        if wear > 200:
            suggestions.append("Tool wear is high → Replace tool")

    if not suggestions:
        suggestions.append("No critical issue detected, monitor system")

    return suggestions

def check_consistency(probability, sentiment):
    if probability < 0.3 and sentiment == "negative":
        return "WARNING: Possible sensor mismatch or early-stage fault"

    return None

st.title("Digital Twin Predictive Maintenance System")

st.header("Enter Sensor Data")

air_temp = st.number_input("Air Temperature (K)", value=298.0)
process_temp = st.number_input("Process Temperature (K)", value=308.0)
speed = st.number_input("Rotational Speed (rpm)", value=1500)
torque = st.number_input("Torque (Nm)", value=40.0)
wear = st.number_input("Tool Wear (min)", value=100)

st.header("Technician Feedback")

feedback = st.text_area("Enter machine condition")

def calculate_risk(probability, sentiment):
    if probability > 0.7 or sentiment == "negative":
        return "HIGH RISK"
    elif probability > 0.4:
        return "MEDIUM RISK"
    else:
        return "LOW RISK"

if st.button("Analyze Machine"):

    sensor_data = [air_temp, process_temp, speed, torque, wear]

    pred, prob = predict_failure(sensor_data)
    sentiment = predict_sentiment(feedback)

    risk = calculate_risk(prob, sentiment)

    warning = check_consistency(prob, sentiment)

    suggestions = analyze_feedback(feedback, sensor_data)

    st.subheader("Results")

    st.subheader("System Suggestions")

    if warning:
        st.warning(warning)

    for s in suggestions:
        st.write("-", s)

    st.write("Failure Prediction:", pred)
    st.write("Failure Probability:", round(prob * 100, 2), "%")
    st.write("Technician Sentiment:", sentiment)

    if risk == "HIGH RISK":
        st.error(risk)
    elif risk == "MEDIUM RISK":
        st.warning(risk)
    else:
        st.success(risk)