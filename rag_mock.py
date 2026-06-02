import json
import os

class RAGMock:
    def __init__(self, data_path: str = "data/menu.json"):
        self.data_path = data_path
        self.menu_database = self._load_data()

    def _load_data(self):
        if os.path.exists(self.data_path):
            with open(self.data_path, 'r') as f:
                return json.load(f)
        return []

    def retrieve_menu_items(self, entities: dict) -> list:
        """
        Simulates retrieving relevant menu items from a vector database or search index.
        In a real app, this would use semantic search on the menu database.
        For this prototype, we'll just return the entire menu and let ASP do the filtering,
        or we could do a coarse filter here (e.g., matching keywords).
        """
        # For a small prototype, returning the entire dataset is fine,
        # as ASP will enforce the exact constraints.
        print(f"[RAG] Retrieved {len(self.menu_database)} items from the database.")
        return self.menu_database
