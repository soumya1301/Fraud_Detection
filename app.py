from flask import Flask, render_template, request
import joblib
import pandas as pd

model = joblib.load("fraud_detection_pipeline.pkl")

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():

    transaction_type = request.form["type"]
    amount = float(request.form["amount"])
    oldbalanceOrg = float(request.form["oldbalanceOrg"])
    newbalanceOrig = float(request.form["newbalanceOrig"])
    oldbalanceDest = float(request.form["oldbalanceDest"])
    newbalanceDest = float(request.form["newbalanceDest"])

    input_data = pd.DataFrame([{
        "type": transaction_type,
        "amount": amount,
        "oldbalanceOrg": oldbalanceOrg,
        "newbalanceOrig": newbalanceOrig,
        "oldbalanceDest": oldbalanceDest,
        "newbalanceDest": newbalanceDest
    }])

    prediction = model.predict(input_data)[0]

    if prediction == 1:
        message = "⚠️ This transaction is likely to be Fraud."
    else:
        message = "✅ This transaction appears to be Genuine."

    return render_template(
        "index.html",
        prediction_text=f"Prediction: {prediction}",
        result=message
    )

if __name__ == "__main__":
    app.run(debug=True)