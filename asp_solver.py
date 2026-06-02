import clingo

class ASPSolver:
    def __init__(self, kb_path: str = "knowledge_base.lp"):
        self.kb_path = kb_path

    def solve(self, menu_items: list, entities: dict) -> list:
        """
        Takes the menu items and extracted constraints, builds an ASP program,
        and uses clingo to find valid meals.
        """
        # 1. Initialize Clingo control
        ctl = clingo.Control()
        
        # 2. Load the base knowledge base
        ctl.load(self.kb_path)
        
        # 3. Add dynamic facts based on RAG retrieval
        for item in menu_items:
            m_id = item['id']
            price = int(item['price'])
            
            ctl.add("base", [], f'meal("{m_id}", "{item["name"]}", {price}).')
            
            if 'calories' in item:
                ctl.add("base", [], f'meal_calories("{m_id}", {item["calories"]}).')
            
            for tag in item.get('dietary_tags', []):
                ctl.add("base", [], f'dietary_tag("{m_id}", "{tag}").')
                
            for allergen in item.get('allergens', []):
                ctl.add("base", [], f'allergen("{m_id}", "{allergen}").')
                
            for meal_type in item.get('meal_types', []):
                ctl.add("base", [], f'meal_type("{m_id}", "{meal_type}").')
                
            for nut in item.get('nutrition_tags', []):
                ctl.add("base", [], f'nutrition_tag("{m_id}", "{nut}").')
                
            for ing in item.get('ingredients', []):
                # We do simple substring matching to feed basic ingredients to ASP 
                # (e.g., if ingredient list says "chicken breast", we map "chicken" to it)
                if "chicken" in ing.lower():
                    ctl.add("base", [], f'ingredient("{m_id}", "chicken").')
                if "beef" in ing.lower():
                    ctl.add("base", [], f'ingredient("{m_id}", "beef").')
                if "tofu" in ing.lower():
                    ctl.add("base", [], f'ingredient("{m_id}", "tofu").')
                if "salmon" in ing.lower():
                    ctl.add("base", [], f'ingredient("{m_id}", "salmon").')
                if "shrimp" in ing.lower():
                    ctl.add("base", [], f'ingredient("{m_id}", "shrimp").')
                if "lentils" in ing.lower():
                    ctl.add("base", [], f'ingredient("{m_id}", "lentils").')
                if "beans" in ing.lower():
                    ctl.add("base", [], f'ingredient("{m_id}", "beans").')
                if "onions" in ing.lower():
                    ctl.add("base", [], f'ingredient("{m_id}", "onions").')
                if "garlic" in ing.lower():
                    ctl.add("base", [], f'ingredient("{m_id}", "garlic").')
                if "tomato" in ing.lower():
                    ctl.add("base", [], f'ingredient("{m_id}", "tomato").')
                    
            for flav in item.get('flavors', []):
                ctl.add("base", [], f'flavor("{m_id}", "{flav}").')
                
            for tag in item.get('tags', []):
                ctl.add("base", [], f'tag("{m_id}", "{tag}").')
                
        # 4. Add dynamic constraints based on LLM extraction
        if entities.get('budget') is not None:
            ctl.add("base", [], f'max_budget({entities["budget"]}).')
        else:
            ctl.add("base", [], 'max_budget(9999).')
            
        if entities.get('diet') is not None:
            ctl.add("base", [], f'require_diet("{entities["diet"]}").')
            
        for allergy in entities.get('allergies', []):
            ctl.add("base", [], f'has_allergy("{allergy}").')
            
        if entities.get('meal_type') is not None:
            ctl.add("base", [], f'require_meal_type("{entities["meal_type"]}").')
            
        if entities.get('calories_limit') is not None:
            ctl.add("base", [], f'max_calories({entities["calories_limit"]}).')
            
        for nut in entities.get('nutrition_tags', []):
            ctl.add("base", [], f'require_nutrition("{nut}").')
            
        for ing in entities.get('ingredients', []):
            ctl.add("base", [], f'require_ingredient("{ing}").')
            
        for ing in entities.get('excluded_ingredients', []):
            ctl.add("base", [], f'exclude_ingredient("{ing}").')
            
        for flav in entities.get('flavors', []):
            ctl.add("base", [], f'require_flavor("{flav}").')
            
        for tag in entities.get('tags', []):
            ctl.add("base", [], f'require_tag("{tag}").')

        # 5. Ground and solve
        ctl.ground([("base", [])])
        
        valid_meal_ids = []
        
        def on_model(model):
            for atom in model.symbols(shown=True):
                if atom.name == "valid_meal":
                    valid_meal_ids.append(atom.arguments[0].string)
                    
        result = ctl.solve(on_model=on_model)
        
        # Filter the original menu items based on the valid IDs
        valid_items = [item for item in menu_items if item['id'] in valid_meal_ids]
        
        return valid_items
