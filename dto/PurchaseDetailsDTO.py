from pydantic import BaseModel, ConfigDict
from typing import Optional

from dto.CustomerInformationDTO import CustomerInformationDTO
from dto.ProductDTO import ProductDTO

class PurchaseDetailsDTO(BaseModel):
    id: Optional[int] = None
    product: ProductDTO
    customerInformation: CustomerInformationDTO
    quantity: int

    model_config = ConfigDict(from_attributes=True)