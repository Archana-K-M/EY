from flask import Blueprint, request
from flask import current_app
from utils.response_formatter import success_response, error_response
from utils.jwt_utils import decode_jwt

from orchestrator.sales_orchestrator import SalesOrchestrator

chat_bp = Blueprint('chat', __name__)

orchestrator = SalesOrchestrator()

def get_username_from_token():
    auth_header = request.headers.get("Authorization", "")
    if not auth_header.startswith("Bearer "):
        return None
    token = auth_header.removeprefix("Bearer ").strip()
    payload = decode_jwt(token)
    if not payload:
        return None
    return payload.get("username")

@chat_bp.route('/chat/message', methods=['POST'])
def chat_message():
    username = get_username_from_token()
    if not username:
        return error_response("Unauthorized", 401)

    data = request.json
    if not data or "message" not in data or "channel" not in data:
        return error_response("Missing 'message' or 'channel' in request", 400)

    message = data["message"]
    channel = data["channel"]

    result = orchestrator.process_chat_message(username, message, channel)

    if "error" in result:
        return error_response(result["error"], 400)

    return success_response(result)