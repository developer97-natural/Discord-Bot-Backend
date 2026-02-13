from pydantic import BaseModel, Field
from typing import Optional


class ItemBase(BaseModel):
    """Base item schema with common fields."""
    name: str = Field(..., min_length=1, max_length=100, description="Item name")
    description: str = Field(..., min_length=1, max_length=500, description="Item description")


class ItemCreate(ItemBase):
    """Schema for creating a new item."""
    pass


class ItemUpdate(BaseModel):
    """Schema for updating an item."""
    name: Optional[str] = Field(None, min_length=1, max_length=100, description="Item name")
    description: Optional[str] = Field(None, min_length=1, max_length=500, description="Item description")


class ItemResponse(ItemBase):
    """Schema for item response."""
    id: int = Field(..., description="Item ID")
    
    class Config:
        from_attributes = True


class ItemListResponse(BaseModel):
    """Schema for list of items response."""
    items: list[ItemResponse]
    total: int
