from flask import Blueprint, request, jsonify, current_app
import jwt
import datetime
from functools import wraps

auth_bp = Blueprint("auth", __name__)


def generate_token(username: str) -> str:
    """Generate a JWT token for the given username."""
    payload = {
        "sub": username,
        "iat": datetime.datetime.utcnow(),
        "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=8),
    }
    return jwt.encode(payload, current_app.config["JWT_SECRET_KEY"], algorithm="HS256")


def token_required(f):
    """Decorator to protect routes with JWT authentication."""
    @wraps(f)
    def decorated(*args, **kwargs):
        token = None
        auth_header = request.headers.get("Authorization", "")
        if auth_header.startswith("Bearer "):
            token = auth_header.split(" ", 1)[1]

        if not token:
            return jsonify({"success": False, "error": "Authorization token is missing"}), 401

        try:
            data = jwt.decode(token, current_app.config["JWT_SECRET_KEY"], algorithms=["HS256"])
            request.current_user = data["sub"]
        except jwt.ExpiredSignatureError:
            return jsonify({"success": False, "error": "Token has expired"}), 401
        except jwt.InvalidTokenError:
            return jsonify({"success": False, "error": "Invalid token"}), 401

        return f(*args, **kwargs)
    return decorated


@auth_bp.route("/login", methods=["POST"])
def login():
    """
    POST /api/login
    Body: { "username": "admin", "password": "admin" }
    Returns JWT token on success.
    """
    data = request.get_json(silent=True)
    if not data:
        return jsonify({"success": False, "error": "Request body must be JSON"}), 400

    username = data.get("username", "").strip()
    password = data.get("password", "").strip()

    if not username or not password:
        return jsonify({"success": False, "error": "Username and password are required"}), 400

    admin_user = current_app.config["ADMIN_USERNAME"]
    admin_pass = current_app.config["ADMIN_PASSWORD"]

    if username == admin_user and password == admin_pass:
        token = generate_token(username)
        return jsonify({
            "success": True,
            "token": token,
            "username": username,
            "message": "Login successful",
        }), 200

    return jsonify({"success": False, "error": "Invalid username or password"}), 401


@auth_bp.route("/verify", methods=["GET"])
@token_required
def verify_token():
    """GET /api/verify — verify a JWT token is still valid."""
    return jsonify({"success": True, "user": request.current_user}), 200
