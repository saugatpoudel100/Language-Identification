import joblib

# Load saved model and vectorizer
model = joblib.load("language_model.pkl")
vectorizer = joblib.load("vectorizer.pkl")

def predict_language(text):
    vec = vectorizer.transform([text])
    prediction = model.predict(vec)[0]
    return prediction

# User input
while True:
    user_text = input("\nEnter text (or type 'exit' to quit): ")

    if user_text.lower() == "exit":
        print("Exiting...")
        break

    language = predict_language(user_text)
    print(f"Predicted Language: {language}")
