from flask import Flask, request, jsonify
from parking import get_slots, park, leave

app = Flask(__name__)

@app.route("/")
def home():
    return "Parking API Running 🚗"

@app.route("/slots", methods=["GET"])
def slots():
    return jsonify(get_slots())

@app.route("/park", methods=["POST"])
def park_car():
    return jsonify(park())

@app.route("/leave", methods=["POST"])
def leave_car():
    data = request.get_json()
    slot_number = data.get("slot") - 1
    return jsonify(leave(slot_number))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)