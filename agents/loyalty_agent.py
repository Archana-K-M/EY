class LoyaltyAgent:
    # Dummy loyalty discount data
    LOYALTY_DISCOUNTS = {
        "bronze": 0.02,
        "silver": 0.05,
        "gold": 0.10,
        "platinum": 0.15,
    }

    FIRST_TIME_BUYER_DISCOUNT = 0.05

    def __init__(self):
        pass

    def apply_discounts(self, user_profile: dict, original_price: float, first_time_buyer=False):
        tier = user_profile.get("loyalty_tier", "bronze").lower()
        discount_pct = self.LOYALTY_DISCOUNTS.get(tier, 0)
        discount_amount = original_price * discount_pct
        if first_time_buyer:
            discount_amount += original_price * self.FIRST_TIME_BUYER_DISCOUNT
        final_price = original_price - discount_amount
        return max(final_price, 0)