from pydantic import BaseModel,ConfigDict
from typing import Optional

class CustomerInformationDTO(BaseModel):
    id: Optional[int] = None
    name: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)