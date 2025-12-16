from db.postgres import db
from db.models import Order

class FulfillmentAgent:
    def __init__(self):
        pass

    def create_order(self, user_id: str, items: list, total_amount: float, fulfillment_type: str):
        from json import dumps
        order = Order(
            user_id=user_id,
            items=dumps(items),
            total_amount=total_amount,
            status="PLACED",
            fulfillment_type=fulfillment_type
        )
        db.session.add(order)
        db.session.commit()

        # Immediately confirm for demo purpose
        order.status = "CONFIRMED"
        db.session.commit()

        return order

    def get_order(self, order_id: int):
        return Order.query.filter_by(id=order_id).first()