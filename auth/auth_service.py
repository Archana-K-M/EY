from werkzeug.security import generate_password_hash, check_password_hash
from flask import current_app
from db.mongo import mongo
from utils.jwt_utils import encode_jwt

COLLECTION = "customers"

def register_user(user_data: dict) -> dict:
    """
    user_data keys: username, password, loyalty_tier, preferred_sizes, channel
    """
    existing_user = mongo.db[COLLECTION].find_one({"username": user_data['username']})
    if existing_user:
        return None  # user exists
    
    hashed_password = generate_password_hash(user_data['password'])
    user_doc = {
        "username": user_data['username'],
        "password_hash": hashed_password,
        "loyalty_tier": user_data.get("loyalty_tier", "bronze"),
        "preferred_sizes": user_data.get("preferred_sizes", []),
        "channel": user_data.get("channel", "app"),
        "created_at": None,
        "context": {}
    }
    mongo.db[COLLECTION].insert_one(user_doc)
    return user_doc

def authenticate_user(username: str, password: str) -> dict:
    user = mongo.db[COLLECTION].find_one({"username": username})
    if user and check_password_hash(user['password_hash'], password):
        return user
    return None

def generate_token(user: dict) -> str:
    payload = {"username": user["username"], "channel": user.get("channel", "app")}
    token = encode_jwt(payload)
    return token