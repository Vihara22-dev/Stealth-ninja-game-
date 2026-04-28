import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import train_test_split
import joblib

# Load dataset
data = pd.read_csv("dataset.csv")

X = data.drop("label", axis=1)
y = data["label"]

# Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# Models
rf = RandomForestClassifier(n_estimators=100)
knn = KNeighborsClassifier(n_neighbors=5)

rf.fit(X_train, y_train)
knn.fit(X_train, y_train)

# Save models
joblib.dump(rf, "rf_model.pkl")
joblib.dump(knn, "knn_model.pkl")

print("Models trained and saved.")




flask app
from flask import Flask, render_template, request
import joblib
from utils import extract_features

app = Flask(__name__)

# Load models
rf = joblib.load("rf_model.pkl")
knn = joblib.load("knn_model.pkl")

@app.route("/", methods=["GET", "POST"])
def index():
    result = None

    if request.method == "POST":
        url = request.form["url"]

        features = extract_features(url)
        features = [features]

        rf_pred = rf.predict(features)[0]
        knn_pred = knn.predict(features)[0]

        # Ensemble decision
        final = "Phishing" if (rf_pred + knn_pred) > 0 else "Legitimate"

        result = {
            "rf": rf_pred,
            "knn": knn_pred,
            "final": final

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
