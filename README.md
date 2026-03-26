Project Title:
# Digital Twin Predictive Maintenance System

Description:
This project is an AI-based Digital Twin system that predicts machine failure using sensor data and enhances decision-making by incorporating technician feedback using NLP.

It combines Machine Learning and Natural Language Processing to provide real-time risk analysis and intelligent suggestions.

Features:
- Machine failure prediction using Random Forest
- Technician feedback sentiment analysis using NLP
- Integrated risk assessment system
- Interactive dashboard using Streamlit

Technologies Used:
- Python
- Scikit-learn
- Pandas
- Streamlit
- NLP (TF-IDF + Logistic Regression)

How It Works:
1. Sensor data is input into the ML model
2. Model predicts probability of machine failure
3. Technician feedback is analyzed using NLP
4. Both outputs are combined to generate a final risk level

Run the Project:
pip install -r requirements.txt
streamlit run src/app.py

Sample Output:
- Failure Prediction: No
- Sentiment: Negative
- Risk Level: HIGH

## Dashboard Preview

[App Screenshot]

Low Risk
![alt text](image.png)
![alt text](image-1.png)

High Risk
![alt text](image-2.png)
![alt text](image-3.png)