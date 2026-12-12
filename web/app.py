import os
import requests
from flask import Flask, jsonify

app = Flask(__name__)
API_URL = os.getenv("API_URL", "http://localhost:5000")

@app.route("/health")
def health():
    return jsonify(status="ok")

@app.route("/")
def home():
    try:
        data = requests.get(f"{API_URL}/api/message", timeout=3).json()
        return f"<h1>Web service</h1><p>API says: {data['message']} (version {data['version']})</p>"
    except Exception as e:
        return f"<h1>Web service</h1><p>Could not reach API: {e}</p>", 502
