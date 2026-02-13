from typing import Any, Dict, Optional


def create_response(data: Any = None, message: str = "Success", status_code: int = 200) -> Dict[str, Any]:
    """Create a standardized API response."""
    response = {
        "success": status_code < 400,
        "message": message,
    }
    if data is not None:
        response["data"] = data
    return response


def paginate(items: list, page: int = 1, page_size: int = 10) -> Dict[str, Any]:
    """Paginate a list of items."""
    total = len(items)
    start = (page - 1) * page_size
    end = start + page_size
    paginated_items = items[start:end]
    
    return {
        "items": paginated_items,
        "total": total,
        "page": page,
        "page_size": page_size,
        "pages": (total + page_size - 1) // page_size,
    }
