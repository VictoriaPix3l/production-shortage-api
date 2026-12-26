from flask import Flask, jsonify

app = Flask(__name__)


@app.get("/")
def home():
    return jsonify({
        "message": "Production Shortage API",
        "status": "running"
    }), 200


@app.get("/health")
def health():
    return jsonify({"status": "ok"}), 200
