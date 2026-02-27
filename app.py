from flask import Flask, request, jsonify
import numpy as np

app = Flask(__name__)

# Dummy ML prediction function
def predict_stage(image):
    stages = [
        "Stage 0 - In Situ",
        "Stage 1 - Early Melanoma",
        "Stage 2 - Local Melanoma",
        "Stage 3 - Regional Melanoma",
        "Stage 4 - Advanced Melanoma"
    ]
    return np.random.choice(stages)

@app.route('/')
def home():
    return "Melanoma Stage Detection System is Running"

@app.route('/predict', methods=['POST'])
def predict():
    stage = predict_stage(None)
    return jsonify({"Predicted Stage": stage})

if __name__ == '__main__':
    app.run(debug=True)