from sqlalchemy import Column, Integer, Float, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime

from app.database import Base


class FinancialData(Base):
    __tablename__ = "financial_data"

    id = Column(Integer, primary_key=True, index=True)

    msme_id = Column(Integer, ForeignKey("msme_profile.id"))

    monthly_income = Column(Float)

    monthly_expense = Column(Float)

    gst_turnover = Column(Float)

    upi_collection = Column(Float)

    average_bank_balance = Column(Float)

    employee_count = Column(Integer)

    last_updated = Column(DateTime, default=datetime.utcnow)

    msme = relationship("MSMEProfile")