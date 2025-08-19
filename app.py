from flask import Flask, request, jsonify
import re

app = Flask(__name__)

# In-memory feedback store
feedbacks = []


# --------------------
# Email Validation
# --------------------
def valid_email(email):
    regex = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return re.match(regex, email) is not None


# --------------------
# Routes
# --------------------
@app.route("/", methods=["GET"])
def home():
    return {
        "status": 200,
        "message": "📩 Welcome to Feedback Collection API",
        "endpoints": {
            "POST /feedback": "Submit feedback",
            "GET /feedbacks": "List all feedbacks"
        }
    }


@app.route("/feedback", methods=["POST"])
def add_feedback():
    data = request.get_json()

    if not data or not data.get("name") or not data.get("email") or not data.get("message"):
        return jsonify({"status": 400, "message": "Fields 'name', 'email', 'message' are required"}), 400

    if not valid_email(data["email"]):
        return jsonify({"status": 400, "message": "Invalid email format"}), 400

    feedback = {
        "id": len(feedbacks) + 1,
        "name": data["name"],
        "email": data["email"],
        "message": data["message"]
    }
    feedbacks.append(feedback)

    return jsonify({"status": 201, "message": "🙏 Thank you for your feedback!", "data": feedback}), 201


@app.route("/feedbacks", methods=["GET"])
def list_feedbacks():
    return jsonify({"status": 200, "count": len(feedbacks), "data": feedbacks}), 200


if __name__ == "__main__":
    app.run(debug=True)
