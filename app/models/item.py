# For now, using in-memory storage
# In production, replace with SQLAlchemy/Tortoise ORM models

from typing import Dict, List, Optional

# In-memory storage (replace with database in production)
_items_db: List[Dict] = []
_next_id: int = 1


class ItemModel:
    """In-memory item model. Replace with ORM model in production."""
    
    @staticmethod
    def get_all() -> List[Dict]:
        """Get all items."""
        return _items_db.copy()
    
    @staticmethod
    def get_by_id(item_id: int) -> Optional[Dict]:
        """Get item by ID."""
        return next((item for item in _items_db if item["id"] == item_id), None)
    
    @staticmethod
    def create(name: str, description: str) -> Dict:
        """Create a new item."""
        global _next_id
        new_item = {
            "id": _next_id,
            "name": name,
            "description": description,
        }
        _items_db.append(new_item)
        _next_id += 1
        return new_item
    
    @staticmethod
    def update(item_id: int, name: str, description: str) -> Optional[Dict]:
        """Update an existing item."""
        item_index = next((i for i, item in enumerate(_items_db) if item["id"] == item_id), None)
        if item_index is None:
            return None
        
        updated_item = {
            "id": item_id,
            "name": name,
            "description": description,
        }
        _items_db[item_index] = updated_item
        return updated_item
    
    @staticmethod
    def delete(item_id: int) -> bool:
        """Delete an item."""
        item_index = next((i for i, item in enumerate(_items_db) if item["id"] == item_id), None)
        if item_index is None:
            return False
        
        _items_db.pop(item_index)
        return True
    
    @staticmethod
    def count() -> int:
        """Get total count of items."""
        return len(_items_db)
