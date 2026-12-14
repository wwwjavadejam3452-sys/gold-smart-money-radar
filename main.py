
from flask import Flask, jsonify
from datetime import datetime, timezone

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "project": "GOLD SMART MONEY RADAR",
        "status": "RUNNING",
        "market": "XAUUSD",
        "message": "Gold radar server is ready",
        "time": datetime.now(timezone.utc).isoformat()
    })

@app.route("/signal")
def signal():
    return jsonify({
        "symbol": "XAUUSD",
        "signal": "WAIT",
        "entry": None,
        "target": None,
        "note": "Live market data connection is not configured yet"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
