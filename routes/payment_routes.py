from flask import Blueprint, request
from utils.jwt_utils import decode_jwt
from utils.response_formatter import success_response, error_response
from orchestrator.sales_orchestrator import SalesOrchestrator

payment_bp = Blueprint('payment', __name__)

def get_username_from_token():
    auth_header = request.headers.get("Authorization", "")
    if not auth_header.startswith("Bearer "):
        return None
    token = auth_header.removeprefix("Bearer ").strip()
    payload = decode_jwt(token)
    if not payload:
        return None
    return payload.get("username")

orchestrator = SalesOrchestrator()

@payment_bp.route('/payment/initiate', methods=['POST'])
def initiate_payment():
    username = get_username_from_token()
    if not username:
        return error_response("Unauthorized", 401)

    data = request.json
    if not data or not all(k in data for k in ("order_id", "amount")):
        return error_response("Missing order_id or amount", 400)

    response = orchestrator.payment_agent.initiate_payment(data['order_id'], data['amount'])
    return success_response(response, "Payment processed (dummy)")

@payment_bp.route('/payment/status', methods=['GET'])
def payment_status():
    username = get_username_from_token()
    if not username:
        return error_response("Unauthorized", 401)

    transaction_id = request.args.get("transaction_id")
    if not transaction_id:
        return error_response("Missing transaction_id query param", 400)

    payment = orchestrator.payment_agent.get_payment_status(transaction_id)
    if not payment:
        return error_response("Payment not found", 404)
    return success_response(payment)