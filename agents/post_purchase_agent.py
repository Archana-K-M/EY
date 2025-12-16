class PostPurchaseAgent:
    def send_follow_up(self, user_id: str):
        # Dummy function to simulate sending followup WhatsApp message
        # Recommend complementary products - hardcoded for demo
        recommended = [
            {"product_id": "p101", "name": "Matching Belt"},
            {"product_id": "p102", "name": "Socks pack"}
        ]
        # In real scenario, trigger WhatsApp/message to user_id
        return {
            "message": f"Hi {user_id}, thank you for your order. We recommend these complementary products:",
            "recommendations": recommended
        }