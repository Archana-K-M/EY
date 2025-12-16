import json

class InventoryAgent:
    def __init__(self):
        with open("seed_data/inventory.json", "r") as f:
            self.inventory = json.load(f)  # dict keyed by product_id, store_id

    def check_availability(self, product_ids: list, store_id: str):
        """
        Returns dict with product_id: stock_status (in_stock, low_stock, out_of_stock)
        """
        results = {}
        for pid in product_ids:
            stock_info = self.inventory.get(pid, {}).get(store_id)
            if stock_info is None:
                results[pid] = "out_of_stock"
            else:
                qty = stock_info.get("quantity", 0)
                if qty == 0:
                    results[pid] = "out_of_stock"
                elif qty < 5:
                    results[pid] = "low_stock"
                else:
                    results[pid] = "in_stock"
        return results