import os
from flask import Flask, jsonify

app = Flask(__name__)
VERSION = os.getenv("APP_VERSION", "1.0")

@app.route("/health")
def health():
    if os.getenv("FAIL_HEALTH") == "true":
        return jsonify(status="unhealthy"), 500
    return jsonify(status="ok")

@app.route("/api/message")
def message():
    return jsonify(message="Hello from the API service", version=VERSION)
