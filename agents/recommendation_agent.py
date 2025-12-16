import json
from flask import current_app
from typing import List

class RecommendationAgent:
    def __init__(self):
        # Load products seed JSON
        with open("seed_data/products.json", "r") as f:
            self.products = json.load(f)

    def recommend(self, message: str, preferred_sizes: List[str]) -> List[dict]:
        """
        Dummy logic: look for price, category keywords in message
        and preferred sizes, then filter products accordingly.
        Return top 3.
        """
        filtered = self.products

        # Extract price limit from message if any
        price_limit = None
        import re
        match = re.search(r"under\s*(\d+)", message.lower())
        if match:
            price_limit = float(match.group(1))

        # Extract category keywords 
        # For demo, we scan for hardcoded categories in message
        categories = ["formal shirt", "jeans", "t-shirt", "shirt", "pants", "shoes", "jacket"]
        matched_cat = None
        for cat in categories:
            if cat in message.lower():
                matched_cat = cat
                break
        
        # Filter by category if found
        if matched_cat:
            filtered = [p for p in filtered if matched_cat in p['category'].lower()]
        # Filter by price
        if price_limit:
            filtered = [p for p in filtered if p['price'] <= price_limit]
        # Filter by size if preferred_sizes provided
        if preferred_sizes:
            filtered = [p for p in filtered if any(size in p.get('sizes', []) for size in preferred_sizes)]
        
        # Return top 3
        return filtered[:3]