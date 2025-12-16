from flask import Blueprint, request
from utils.response_formatter import success_response, error_response
from utils.jwt_utils import decode_jwt
from orchestrator.sales_orchestrator import SalesOrchestrator
from db.postgres import db
from db.models import Order
import json

order_bp = Blueprint('order', __name__)

def get_username_from_token():
    auth_header = request.headers.get("Authorization", "")
    if not auth_header.startswith("Bearer "):
        return None
    token = auth_header.removeprefix("Bearer ").strip()
    payload = decode_jwt(token)
    if not payload:
        return None
    return payload.get("username")

@order_bp.route('/order/create', methods=['POST'])
def create_order():
    username = get_username_from_token()
    if not username:
        return error_response("Unauthorized", 401)

    data = request.json
    if not data or not all(k in data for k in ("items", "total_amount", "fulfillment_type")):
        return error_response("Missing required fields", 400)

    orchestrator = SalesOrchestrator()

    order = orchestrator.fulfillment_agent.create_order(
        user_id=username,
        items=data['items'],
        total_amount=data['total_amount'],
        fulfillment_type=data['fulfillment_type']
    )
    return success_response({"order_id": order.id}, "Order created successfully")

@order_bp.route('/order/<int:order_id>', methods=['GET'])
def get_order(order_id):
    username = get_username_from_token()
    if not username:
        return error_response("Unauthorized", 401)

    order = Order.query.filter_by(id=order_id).first()
    if not order:
        return error_response("Order not found", 404)
    if order.user_id != username:
        return error_response("Forbidden", 403)

    response = {
        "order_id": order.id,
        "user_id": order.user_id,
        "items": json.loads(order.items),
        "total_amount": order.total_amount,
        "status": order.status,
        "fulfillment_type": order.fulfillment_type,
        "created_at": order.created_at.isoformat(),
        "updated_at": order.updated_at.isoformat()
    }
    return success_response(response)