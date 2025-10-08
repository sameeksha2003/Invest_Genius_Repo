from flask import Blueprint, request, jsonify
from utils.prompt_engine import get_response

chat_route = Blueprint('chat_route', __name__)

@chat_route.route("/", methods=["POST"])
def chat():
    user_input = request.json.get("message", "")
    if not user_input:
        return jsonify({"error": "Message is required"}), 400

    response = get_response(user_input)
    return jsonify({"reply": response})
