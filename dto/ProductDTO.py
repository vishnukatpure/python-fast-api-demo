from pydantic import BaseModel,ConfigDict
from typing import Optional

class ProductDTO(BaseModel):
    id: Optional[int] = None
    name: Optional[str] = None
    description: Optional[str] = None
    price: Optional[float] = None
    quantity: Optional[int] = None

    model_config = ConfigDict(from_attributes=True)