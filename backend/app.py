from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "application": "CampusConnect",
        "message": "Backend is running"
    })

@app.route("/api/jobs")
def jobs():
    return jsonify([
        {"id": 1, "company": "ABC Technologies", "role": "Software Developer"},
        {"id": 2, "company": "XYZ Solutions", "role": "DevOps Engineer"}
    ])

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
