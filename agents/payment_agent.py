import uuid
from random import choice

class PaymentAgent:
    def __init__(self):
        # In-memory dictionary to simulate payment statuses for demo
        self.payment_db = {}

    def initiate_payment(self, order_id: int, amount: float):
        # Randomly simulate success/failure
        status = choice(['SUCCESS', 'FAILURE'])
        transaction_id = str(uuid.uuid4())

        self.payment_db[transaction_id] = {
            "order_id": order_id,
            "amount": amount,
            "status": status
        }
        return {"transaction_id": transaction_id, "status": status}

    def get_payment_status(self, transaction_id: str):
        return self.payment_db.get(transaction_id, None)