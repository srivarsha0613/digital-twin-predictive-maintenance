data = [
    ("machine running smoothly", "positive"),
    ("no issues detected", "positive"),
    ("temperature stable and normal", "positive"),
    ("performance is good", "positive"),

    ("vibration increasing", "negative"),
    ("overheating observed", "negative"),
    ("machine making unusual noise", "negative"),
    ("tool wear is high", "negative"),
    ("frequent breakdown happening", "negative")
]

texts = [d[0] for d in data]
labels = [d[1] for d in data]

from sklearn.feature_extraction.text import TfidfVectorizer
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(texts)

from sklearn.linear_model import LogisticRegression
model = LogisticRegression()
model.fit(X, labels)

def predict_sentiment(text):
    text_vec = vectorizer.transform([text])
    prediction = model.predict(text_vec)
    return prediction[0]

if __name__ == "__main__":
    test = "machine overheating and vibration increasing"
    result = predict_sentiment(test)

    print("Sentiment:", result)