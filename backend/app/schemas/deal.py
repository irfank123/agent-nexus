from pydantic import BaseModel, ConfigDict
from datetime import date, datetime
from decimal import Decimal

# Shared properties
class DealBase(BaseModel):
    status: str = "announced"
    announced_date: date | None = None
    expected_close_date: date | None = None
    value: Decimal | None = None

# Properties to receive on item creation
class DealCreate(DealBase):
    target_id: int
    acquirer_id: int

# Properties to receive on item update
class DealUpdate(DealBase):
    pass

# Properties to return to client
class Deal(DealBase):
    id: int
    target_id: int
    acquirer_id: int
    created_at: datetime
    updated_at: datetime | None = None

    model_config = ConfigDict(from_attributes=True)
