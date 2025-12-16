from flask import Blueprint, request
from auth.auth_service import register_user, authenticate_user, generate_token
from utils.response_formatter import success_response, error_response

auth_bp = Blueprint('auth', __name__, url_prefix='/auth')

@auth_bp.route('/register', methods=['POST'])
def register():
    data = request.json
    if not data or not all(k in data for k in ("username", "password", "channel")):
        return error_response("Missing required fields", 400)

    user = register_user(data)
    if not user:
        return error_response("User already exists", 409)

    token = generate_token(user)
    return success_response({"token": token}, "User registered successfully")

@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.json
    if not data or not all(k in data for k in ("username", "password")):
        return error_response("Missing username or password", 400)

    user = authenticate_user(data['username'], data['password'])
    if not user:
        return error_response("Invalid username or password", 401)

    token = generate_token(user)
    return success_response({"token": token}, "Logged in successfully")