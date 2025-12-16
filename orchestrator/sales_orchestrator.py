from agents.recommendation_agent import RecommendationAgent
from agents.inventory_agent import InventoryAgent
from agents.loyalty_agent import LoyaltyAgent
from agents.payment_agent import PaymentAgent
from agents.fulfillment_agent import FulfillmentAgent
from agents.post_purchase_agent import PostPurchaseAgent
from db.mongo import mongo

class SalesOrchestrator:
    def __init__(self):
        self.recommendation_agent = RecommendationAgent()
        self.inventory_agent = InventoryAgent()
        self.loyalty_agent = LoyaltyAgent()
        self.payment_agent = PaymentAgent()
        self.fulfillment_agent = FulfillmentAgent()
        self.post_purchase_agent = PostPurchaseAgent()

    def process_chat_message(self, username: str, message: str, channel: str):
        # Retrieve user profile & context
        user = mongo.db.customers.find_one({"username": username})
        if not user:
            return {"error": "User not found"}

        preferred_sizes = user.get("preferred_sizes", [])
        loyalty_tier = user.get("loyalty_tier", "bronze")
        context = user.get("context", {})

        # Step 1: Recommendations
        recs = self.recommendation_agent.recommend(message, preferred_sizes)

        # Step 2: Inventory Check (Assuming store_id passed in context or fallback "default_store")
        store_id = context.get("store_id", "default_store")
        product_ids = [p['product_id'] for p in recs]
        inventory_status = self.inventory_agent.check_availability(product_ids, store_id)

        # Step 3: Apply Loyalty & Offers
        recs_with_final_price = []
        for product in recs:
            pid = product["product_id"]
            base_price = product["price"]
            price_after_discount = self.loyalty_agent.apply_discounts(
                user, base_price, first_time_buyer=context.get("first_time_buyer", False)
            )
            recs_with_final_price.append({
                **product,
                "final_price": round(price_after_discount, 2),
                "stock_status": inventory_status.get(pid, "out_of_stock")
            })

        # Save back context (for demo, store last recommendations)
        mongo.db.customers.update_one({"username": username}, {"$set": {"context.recommendations": recs_with_final_price}})
        
        return {
            "recommendations": recs_with_final_price
        }