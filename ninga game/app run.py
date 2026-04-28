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
        }

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)