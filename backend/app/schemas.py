"""
Pydantic models that define the shape of API requests and responses.
These give us automatic validation and clean API docs at /docs.
"""
from typing import List
from pydantic import BaseModel, Field


class GenerateRequest(BaseModel):
    """Incoming payload from the frontend form."""
    product_name: str = Field(..., min_length=1, description="Name of the product")
    category: str = Field(..., min_length=1, description="Product category")
    features: str = Field(..., min_length=1, description="Raw features text from the user")


class GenerateResponse(BaseModel):
    """Structured product copy returned to the frontend."""
    title: str
    description: str
    tagline: str
    key_features: List[str]
