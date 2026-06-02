from llm_mock import LLMMock
from rag_mock import RAGMock
from asp_solver import ASPSolver

class DialogManager:
    def __init__(self):
        self.llm = LLMMock()
        self.rag = RAGMock()
        self.asp = ASPSolver()
        
    def process_input(self, user_input: str) -> str:
        print("\n" + "="*50)
        print(f"USER INPUT: '{user_input}'")
        print("="*50)
        
        # 1. LLM: Intent Extraction & Entity Recognition
        print("\n[1] LLM: Extracting Intents and Entities...")
        llm_response = self.llm.extract_intent_and_entities(user_input)
        intent = llm_response['intent']
        entities = llm_response['entities']
        print(f"    Intent: {intent}")
        print(f"    Entities: {entities}")
        
        # 2. RAG: Retrieve Knowledge
        print("\n[2] RAG: Retrieving Menu Items and Policies...")
        retrieved_items = self.rag.retrieve_menu_items(entities)
        
        # 3. ASP: Logical Validation
        print("\n[3] ASP: Performing Logical Validation...")
        try:
            valid_items = self.asp.solve(retrieved_items, entities)
            print(f"    Found {len(valid_items)} valid item(s) that satisfy all constraints.")
        except Exception as e:
            print(f"    [Error] ASP Solver failed: {e}")
            return "Sorry, I encountered an error while verifying the constraints."
            
        # 4. Verified Response Formulation
        print("\n[4] GOAL TRACKING & DIALOG MANAGER: Formulating Response...")
        
        if intent == "compare_meals":
            if len(valid_items) < 2:
                response = "I couldn't find enough valid meals to compare based on your constraints."
            else:
                # Sort by budget (price)
                sorted_items = sorted(valid_items, key=lambda x: x['price'])
                meal1 = sorted_items[0]
                meal2 = sorted_items[1]
                
                response = f"**Comparison: {meal1['name']} vs. {meal2['name']}**\n\n"
                response += f"- **{meal1['name']}** costs ${meal1['price']:.2f} and has {meal1.get('calories', 'N/A')} calories. It is good for a {', '.join(meal1.get('meal_types', []))} and provides: {', '.join(meal1.get('nutrition_tags', ['general nutrition']))}.\n"
                response += f"- **{meal2['name']}** costs ${meal2['price']:.2f} and has {meal2.get('calories', 'N/A')} calories. It is good for a {', '.join(meal2.get('meal_types', []))} and provides: {', '.join(meal2.get('nutrition_tags', ['general nutrition']))}.\n\n"
                
                response += f"**Why?** {meal1['name']} is the best budget choice at ${meal1['price']:.2f}, while {meal2['name']} is the runner-up at ${meal2['price']:.2f}."
                
        else:
            if not valid_items:
                response = "no available"
            else:
                response = "Here are the recommended meals that have been verified against your constraints:\n"
                for item in valid_items:
                    response += f" - {item['name']} (${item['price']:.2f}) [{item.get('calories', 'N/A')} kcal]\n"
                
        print("\n" + "="*50)
        print("VERIFIED RESPONSE:")
        print(response)
        print("="*50 + "\n")
        
        return response
