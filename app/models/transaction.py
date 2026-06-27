from sqlalchemy import Column, Integer, Float, String, Date, ForeignKey
from sqlalchemy.orm import relationship

from app.database import Base


class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True, index=True)

    msme_id = Column(Integer, ForeignKey("msme_profile.id"), nullable=False)

    transaction_date = Column(Date, nullable=False)

    transaction_type = Column(String(20), nullable=False)   # Credit / Debit

    amount = Column(Float, nullable=False)

    source = Column(String(30))     # UPI, GST, Bank

    description = Column(String(255))

    msme = relationship("MSMEProfile")