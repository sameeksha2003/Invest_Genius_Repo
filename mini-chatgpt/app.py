from flask import Flask
from routes.chat import chat_route
from flask_cors import CORS

app = Flask(__name__)
CORS(app, origins=["http://localhost:3000"], methods=["GET", "POST"], allow_headers=["Content-Type"])
app.register_blueprint(chat_route, url_prefix="/api/chat")

if __name__ == "__main__":
    app.run(port=5003, debug=True)
