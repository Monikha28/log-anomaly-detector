from flask import Flask, render_template, request, jsonify, Response
from datetime import datetime
import os
import json
import random
import csv

app = Flask(__name__)

HISTORY_FILE = "predictions.json"

def predict_anomaly(log_line):
    return "Anomaly" if "error" in log_line.lower() or random.random() > 0.7 else "Normal"

def load_history():
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "r") as f:
            return json.load(f)
    return []

def save_history(history):
    with open(HISTORY_FILE, "w") as f:
        json.dump(history, f, indent=4)

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    history = load_history()

    if request.method == "POST":
        log_line = request.form.get("log")
        if log_line:
            prediction = predict_anomaly(log_line)
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            history.append({"log": log_line, "result": prediction, "timestamp": timestamp})
            save_history(history)
            result = prediction

    normal_count = sum(1 for h in history if h["result"] == "Normal")
    anomaly_count = sum(1 for h in history if h["result"] == "Anomaly")

    return render_template("index.html", result=result, history=history[-10:], normal=normal_count, anomaly=anomaly_count)

@app.route("/upload", methods=["POST"])
def upload():
    file = request.files.get("file")
    history = load_history()
    if file:
        lines = file.read().decode("utf-8").splitlines()
        for line in lines:
            if line.strip():
                prediction = predict_anomaly(line)
                timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                history.append({"log": line.strip(), "result": prediction, "timestamp": timestamp})
        save_history(history)
    return jsonify({"message": "Batch logs processed."})

@app.route("/download")
def download():
    history = load_history()
    def generate():
        yield "Timestamp,Log,Result\n"
        for h in history:
            yield f"{h['timestamp']},{h['log'].replace(',', ' ')},{h['result']}\n"
    return Response(generate(), mimetype="text/csv", headers={"Content-Disposition": "attachment;filename=prediction_history.csv"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

