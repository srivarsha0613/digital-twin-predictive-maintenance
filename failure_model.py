import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier

# -------- LOAD DATA --------
df = pd.read_csv("data/ai4i2020.csv")

# -------- SELECT FEATURES --------
X = df[[
    'Air temperature [K]',
    'Process temperature [K]',
    'Rotational speed [rpm]',
    'Torque [Nm]',
    'Tool wear [min]'
]]

y = df['Machine failure']

# -------- TRAIN TEST SPLIT --------
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42
)

# -------- SCALING --------
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# -------- MODEL TRAINING --------
model = RandomForestClassifier()
model.fit(X_train_scaled, y_train)

# -------- PREDICTION FUNCTION --------
def predict_failure(sensor_values):
    columns = [
        'Air temperature [K]',
        'Process temperature [K]',
        'Rotational speed [rpm]',
        'Torque [Nm]',
        'Tool wear [min]'
    ]

    input_df = pd.DataFrame([sensor_values], columns=columns)

    input_scaled = scaler.transform(input_df)

    prediction = model.predict(input_scaled)
    probability = model.predict_proba(input_scaled)

    return prediction[0], probability[0][1]
# -------- TEST THE MODEL --------
if __name__ == "__main__":
    sample = [298.1, 308.6, 1550, 42.8, 120]

    pred, prob = predict_failure(sample)

    print("Prediction:", pred)
    print("Failure Probability:", prob)