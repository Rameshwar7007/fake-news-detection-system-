import pandas as pd
import re
import joblib

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import PassiveAggressiveClassifier
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    classification_report
)

# ----------------------------
# Load Dataset
# ----------------------------

fake = pd.read_csv("news.csv/Fake.csv")
true = pd.read_csv("news.csv/True.csv")

fake["label"] = "FAKE"
true["label"] = "TRUE"

df = pd.concat([fake, true], ignore_index=True)

# Combine title + text
df["content"] = (
    df["title"].fillna("") + " " + df["text"].fillna("")
)

# ----------------------------
# Text Cleaning
# ----------------------------

def clean_text(text):
    text = str(text).lower()

    text = re.sub(r"http\\S+", "", text)
    text = re.sub(r"www\\S+", "", text)
    text = re.sub(r"[^a-zA-Z ]", " ", text)

    text = re.sub(r"\\s+", " ", text)

    return text.strip()

df["content"] = df["content"].apply(clean_text)

# ----------------------------
# Features
# ----------------------------

X = df["content"]
Y = df["label"]

X_train, X_test, Y_train, Y_test = train_test_split(
    X,
    Y,
    test_size=0.20,
    random_state=42,
    stratify=Y
)

tfidf = TfidfVectorizer(
    stop_words="english",
    max_df=0.7
)

X_train = tfidf.fit_transform(X_train)
X_test = tfidf.transform(X_test)

# ----------------------------
# Train Model
# ----------------------------

model = PassiveAggressiveClassifier(
    max_iter=1000,
    random_state=42
)

model.fit(X_train, Y_train)

prediction = model.predict(X_test)

print("=" * 50)
print("Accuracy :", round(accuracy_score(Y_test, prediction) * 100, 2), "%")
print("=" * 50)

print("\nConfusion Matrix\n")
print(confusion_matrix(Y_test, prediction))

print("\nClassification Report\n")
print(classification_report(Y_test, prediction))

# Save Model
joblib.dump(model, "model.pkl")
joblib.dump(tfidf, "tfidf.pkl")



# ----------------------------
# Predict Function
# ----------------------------

def predict_news(news):
    """
    Returns:
        label -> TRUE / FAKE
        confidence -> 0-100 %
    """

    news = clean_text(news)

    vector = tfidf.transform([news])

    prediction = model.predict(vector)[0]

    try:
        score = abs(model.decision_function(vector)[0])
        confidence = round((1 - (1 / (1 + score))) * 100, 2)
    except:
        confidence = 95.0

    return prediction, confidence


# ----------------------------
# Test Prediction
# ----------------------------

if __name__ == "__main__":

    sample = """
    WASHINGTON (Reuters) - The U.S. Senate voted today on the tax bill.
    """

    result, confidence = predict_news(sample)

    print("\nPrediction :", result)
    print("Confidence :", confidence, "%")


