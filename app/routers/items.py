from typing import List
from fastapi import APIRouter, status
from app.schemas.item import ItemCreate, ItemUpdate, ItemResponse
from app.services.item_service import item_service

router = APIRouter(prefix="/items", tags=["items"])


@router.get("", response_model=List[ItemResponse])
async def get_items():
    """Get all items."""
    return item_service.get_all_items()


@router.get("/{item_id}", response_model=ItemResponse)
async def get_item(item_id: int):
    """Get item by ID."""
    return item_service.get_item_by_id(item_id)


@router.post("", response_model=ItemResponse, status_code=status.HTTP_201_CREATED)
async def create_item(item: ItemCreate):
    """Create a new item."""
    return item_service.create_item(item)


@router.put("/{item_id}", response_model=ItemResponse)
async def update_item(item_id: int, item: ItemUpdate):
    """Update an existing item."""
    return item_service.update_item(item_id, item)


@router.delete("/{item_id}", status_code=status.HTTP_200_OK)
async def delete_item(item_id: int):
    """Delete an item."""
    return item_service.delete_item(item_id)
