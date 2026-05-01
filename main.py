import jwt
import datetime
from flask import Flask, request, jsonify

app = Flask(__name__)
SECRET_KEY = "supersecretkey"  # signs the token

# Fake user database
USERS = {
    "emel@example.com": "1234",
    "alice@example.com": "5678"
}

def generate_token(email):
    payload = {
        "user": email,
        "exp": datetime.datetime.utcnow() + datetime.timedelta(minutes=5)  # expires in 5 min
    }
    return jwt.encode(payload, SECRET_KEY, algorithm="HS256")

def verify_token(token):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
        return payload
    except jwt.ExpiredSignatureError:
        return None  # token expired
    except jwt.InvalidTokenError:
        return None  # invalid token

# ── AUTH ──────────────────────────────────────────

@app.route("/login", methods=["POST"])
def login():
    data = request.json
    email = data.get("email")
    password = data.get("password")

    if email not in USERS or USERS[email] != password:
        return jsonify({"error": "Invalid credentials"}), 401

    token = generate_token(email)
    return jsonify({"token": token})  # send token to client

@app.route("/profile", methods=["GET"])
def profile():
    # Get token from Authorization header
    auth_header = request.headers.get("Authorization")
    if not auth_header:
        return jsonify({"error": "No token provided"}), 401

    token = auth_header.split(" ")[1]  # "Bearer <token>"
    payload = verify_token(token)

    if not payload:
        return jsonify({"error": "Invalid or expired token"}), 401

    return jsonify({"user": payload["user"], "message": "Welcome!"})

if __name__ == "__main__":
    app.run(debug=True)