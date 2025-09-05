from pydantic import BaseModel, ConfigDict
from datetime import date, datetime
from typing import Any

# Shared properties
class FilingBase(BaseModel):
    form_type: str
    sec_accession_number: str
    filing_date: datetime
    report_date: date | None = None
    url: str
    processing_status: str = "pending"

# Properties to receive on item creation
class FilingCreate(FilingBase):
    deal_id: int
    company_id: int

# Properties to receive on item update
class FilingUpdate(BaseModel):
    processing_status: str | None = None
    ai_analysis: Any | None = None


# Properties to return to client
class Filing(FilingBase):
    id: int
    deal_id: int
    company_id: int
    ai_analysis: Any | None = None
    created_at: datetime
    updated_at: datetime | None = None

    model_config = ConfigDict(from_attributes=True)
