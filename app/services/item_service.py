from typing import List, Optional
from fastapi import HTTPException, status
from app.models.item import ItemModel
from app.schemas.item import ItemCreate, ItemUpdate, ItemResponse


class ItemService:
    """Service layer for item business logic."""
    
    @staticmethod
    def get_all_items() -> List[ItemResponse]:
        """Get all items."""
        items = ItemModel.get_all()
        return [ItemResponse(**item) for item in items]
    
    @staticmethod
    def get_item_by_id(item_id: int) -> ItemResponse:
        """Get item by ID."""
        item = ItemModel.get_by_id(item_id)
        if item is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Item with id {item_id} not found"
            )
        return ItemResponse(**item)
    
    @staticmethod
    def create_item(item_data: ItemCreate) -> ItemResponse:
        """Create a new item."""
        item = ItemModel.create(
            name=item_data.name,
            description=item_data.description
        )
        return ItemResponse(**item)
    
    @staticmethod
    def update_item(item_id: int, item_data: ItemUpdate) -> ItemResponse:
        """Update an existing item."""
        existing_item = ItemModel.get_by_id(item_id)
        if existing_item is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Item with id {item_id} not found"
            )
        
        # Use provided values or keep existing ones
        name = item_data.name if item_data.name is not None else existing_item["name"]
        description = item_data.description if item_data.description is not None else existing_item["description"]
        
        updated_item = ItemModel.update(item_id, name, description)
        if updated_item is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Item with id {item_id} not found"
            )
        
        return ItemResponse(**updated_item)
    
    @staticmethod
    def delete_item(item_id: int) -> dict:
        """Delete an item."""
        success = ItemModel.delete(item_id)
        if not success:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Item with id {item_id} not found"
            )
        return {"message": "Item deleted successfully"}


item_service = ItemService()
