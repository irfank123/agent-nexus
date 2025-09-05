from sqlalchemy import Column, Integer, String, DateTime, Date, ForeignKey, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.db.base_class import Base


class Filing(Base):
    id = Column(Integer, primary_key=True, index=True)
    deal_id = Column(Integer, ForeignKey("deal.id"), nullable=False)
    company_id = Column(Integer, ForeignKey("company.id"), nullable=False)
    form_type = Column(String, nullable=False)
    sec_accession_number = Column(String, unique=True, nullable=False)
    filing_date = Column(DateTime(timezone=True), nullable=False)
    report_date = Column(Date)
    url = Column(String, nullable=False)
    processing_status = Column(String, default="pending")
    ai_analysis = Column(JSON)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    deal = relationship("Deal")
    company = relationship("Company")
