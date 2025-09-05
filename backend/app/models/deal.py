from sqlalchemy import Column, Integer, String, DateTime, Date, Numeric, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.db.base_class import Base


class Deal(Base):
    id = Column(Integer, primary_key=True, index=True)
    target_id = Column(Integer, ForeignKey("company.id"), nullable=False)
    acquirer_id = Column(Integer, ForeignKey("company.id"), nullable=False)
    status = Column(String, nullable=False, default="announced")
    announced_date = Column(Date)
    expected_close_date = Column(Date)
    value = Column(Numeric(18, 2))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    target = relationship("Company", foreign_keys=[target_id])
    acquirer = relationship("Company", foreign_keys=[acquirer_id])
