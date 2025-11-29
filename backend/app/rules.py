from app.models import MenuItem, VeganStatus

class RulesEngine:
    def __init__(self):
        self.non_vegan_keywords = [
            "steak", "chicken", "beef", "pork", "lamb", "fish", "salmon", "tuna", 
            "shrimp", "crab", "lobster", "egg", "cheese", "cream", "butter", "milk", 
            "honey", "bacon", "sausage", "ham", "pepperoni", "gelatin"
        ]
        self.vegan_keywords = [
            "vegan", "plant-based", "tofu", "tempeh", "seitan", "lentil", "chickpea"
        ]

    def apply_rules(self, item: MenuItem) -> MenuItem:
        """
        Applies heuristic rules to pre-classify items.
        """
        text = (item.name + " " + (item.description or "")).lower()
        
        # Check for explicit labels in text
        if " (v)" in text or " (vg)" in text or "vegan" in text:
             # This is a weak heuristic, but a start
             pass

        # Check for obvious non-vegan ingredients
        found_non_vegan = [kw for kw in self.non_vegan_keywords if kw in text]
        if found_non_vegan:
            # If it says "vegan" but has "cheese", it might be vegan cheese.
            # So we have to be careful. For now, let's just flag it if no "vegan" keyword is present.
            if not any(vk in text for vk in self.vegan_keywords):
                item.vegan_status = VeganStatus.NOT_VEGAN
                item.explanation = f"Contains {', '.join(found_non_vegan)}"
                item.confidence_score = 0.9
                return item

        return item
