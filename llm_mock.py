import re

class LLMMock:
    def __init__(self):
        pass

    def extract_intent_and_entities(self, user_input: str) -> dict:
        """
        Simulates an LLM extracting intents and entities from user text.
        """
        user_input_lower = user_input.lower()
        
        entities = {
            "budget": None,
            "diet": None,
            "allergies": [],
            "meal_type": None,
            "calories_limit": None,
            "nutrition_tags": [],
            "ingredients": [],
            "excluded_ingredients": [],
            "flavors": [],
            "tags": []
        }
        
        # 1. Intent Detection
        intent = "find_meal"
        if "compare" in user_input_lower:
            intent = "compare_meals"
        
        # 2. Extract Budget
        budget_match = re.search(r'(?:under|less than|budget(?: of)?)\s*\$?(\d+)\b(?!\s*calories)', user_input_lower)
        if budget_match:
            entities["budget"] = int(budget_match.group(1))
        else:
            dollar_match = re.search(r'\$\s*(\d+)', user_input_lower)
            if dollar_match:
                entities["budget"] = int(dollar_match.group(1))
            
        # 3. Extract Diet
        if "vegan" in user_input_lower:
            entities["diet"] = "vegan"
        elif "vegetarian" in user_input_lower or "vegitarian" in user_input_lower:
            entities["diet"] = "vegetarian"
        elif "pescatarian" in user_input_lower:
            entities["diet"] = "pescatarian"
        elif re.search(r'gluten[-‑\s]?free', user_input_lower):
            entities["diet"] = "gluten-free"
            
        # 4. Extract Allergies
        allergens = ["peanuts", "nuts", "dairy", "gluten", "soy", "fish", "shellfish"]
        for allergen in allergens:
            if re.search(fr'(?:allergic to|allergy to|no\s+){allergen}', user_input_lower) or (allergen in user_input_lower and "allergic" in user_input_lower):
                normalized = "peanuts" if allergen == "nuts" else allergen
                if normalized not in entities["allergies"]:
                    entities["allergies"].append(normalized)

        # 5. Extract Meal Type
        for m_type in ["lunch", "dinner", "snack", "breakfast"]:
            if m_type in user_input_lower:
                entities["meal_type"] = m_type
                
        # 6. Extract Calories
        cal_match = re.search(r'(?:under|less than|<)\s*(\d+)\s*calories', user_input_lower)
        if cal_match:
            entities["calories_limit"] = int(cal_match.group(1))
            
        # 7. Extract Nutrition Tags
        if re.search(r'high[-‑\s]?protein', user_input_lower):
            entities["nutrition_tags"].append("high-protein")
        if re.search(r'low[-‑\s]?carb', user_input_lower):
            entities["nutrition_tags"].append("low-carb")
        if re.search(r'high[-‑\s]?fiber', user_input_lower):
            entities["nutrition_tags"].append("high-fiber")
        if re.search(r'low[-‑\s]?fat', user_input_lower):
            entities["nutrition_tags"].append("low-fat")
        if re.search(r'low[-‑\s]?sodium', user_input_lower):
            entities["nutrition_tags"].append("low-sodium")
            
        # 8. Extract Ingredients and Excluded Ingredients
        common_ingredients = ["chicken", "beef", "tofu", "salmon", "shrimp", "lentils", "beans", "onions", "garlic", "tomato"]
        for ing in common_ingredients:
            if re.search(fr'(?:no\s+|without\s+){ing}', user_input_lower):
                entities["excluded_ingredients"].append(ing)
            elif ing in user_input_lower and not re.search(fr'(?:no\s+|without\s+){ing}', user_input_lower):
                entities["ingredients"].append(ing)
                
        # 9. Extract Flavors
        common_flavors = ["spicy", "sweet", "savory", "garlicky"]
        for flav in common_flavors:
            if flav in user_input_lower:
                entities["flavors"].append(flav)
                
        # 10. Extract Tags
        if "kid-friendly" in user_input_lower or "kid friendly" in user_input_lower:
            entities["tags"].append("kid-friendly")

        return {
            "intent": intent,
            "entities": entities
        }

if __name__ == "__main__":
    llm = LLMMock()
    print(llm.extract_intent_and_entities("I need a spicy chicken dish under $15 with low sodium."))
