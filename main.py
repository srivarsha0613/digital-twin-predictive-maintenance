from failure_model import predict_failure
from sentiment_model import predict_sentiment

def calculate_risk(probability, sentiment):
    if probability > 0.7 or sentiment == "negative":
        return "HIGH RISK"

    elif probability > 0.4:
        return "MEDIUM RISK"

    else:
        return "LOW RISK"
    
if __name__ == "__main__":

    # Sample sensor input
    sensor_data = [310, 320, 2000, 80, 250]

    # Sample technician feedback
    feedback = "machine overheating and making noise"

    pred, prob = predict_failure(sensor_data)
    sentiment = predict_sentiment(feedback)

    risk = calculate_risk(prob, sentiment)

    print("Failure Prediction:", pred)
    print("Failure Probability:", prob)
    print("Technician Sentiment:", sentiment)
    print("Final Risk Level:", risk)