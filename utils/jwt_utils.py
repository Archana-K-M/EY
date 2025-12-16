import jwt
from datetime import datetime, timedelta
from flask import current_app

def encode_jwt(payload: dict, expires_delta=None):
    if expires_delta is None:
        expires_delta = timedelta(hours=2)
    to_encode = payload.copy()
    to_encode.update({"exp": datetime.utcnow() + expires_delta})
    token = jwt.encode(to_encode, current_app.config['JWT_SECRET'], algorithm="HS256")
    return token

def decode_jwt(token: str):
    try:
        payload = jwt.decode(token, current_app.config['JWT_SECRET'], algorithms=["HS256"])
        return payload
    except jwt.ExpiredSignatureError:
        return None
    except jwt.InvalidTokenError:
        return None