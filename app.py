from flask import Flask, request, jsonify
from flask_cors import CORS
from pymongo import MongoClient

app = Flask(__name__)
CORS(app)

# 🔗 MongoDB Connection (change if needed)
client = MongoClient("mongodb://localhost:27017/")
db = client["mr_roadiee"]
collection = db["road_data"]

# 🟢 Home route
@app.route("/")
def home():
    return jsonify({"message": "Mr. Roadiee Backend Running 🚀"})

# 🟡 Add road data
@app.route("/add-data", methods=["POST"])
def add_data():
    data = request.json
    collection.insert_one(data)
    return jsonify({"message": "Data added successfully"}), 201

# 🔵 Get all data
@app.route("/get-data", methods=["GET"])
def get_data():
    data = list(collection.find({}, {"_id": 0}))
    return jsonify(data)

# 🔴 Simulated AI detection
@app.route("/detect", methods=["POST"])
def detect():
    data = request.json

    # simple mock logic
    condition = "Good"
    if data.get("potholes", 0) > 2:
        condition = "Poor"
    elif data.get("potholes", 0) > 0:
        condition = "Moderate"

    return jsonify({
        "road_condition": condition,
        "message": "AI analysis complete"
    })

if __name__ == "__main__":
    app.run(debug=True)