from pydantic import BaseModel, ConfigDict
from datetime import datetime

# Shared properties
class CompanyBase(BaseModel):
    name: str
    cik: str

# Properties to receive on item creation
class CompanyCreate(CompanyBase):
    pass

# Properties to receive on item update
class CompanyUpdate(CompanyBase):
    pass

# Properties to return to client
class Company(CompanyBase):
    id: int
    created_at: datetime
    updated_at: datetime | None = None

    model_config = ConfigDict(from_attributes=True)
