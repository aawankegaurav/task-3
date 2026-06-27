from sqlalchemy import Column, Integer, Float, String, ForeignKey
from sqlalchemy.orm import relationship

from app.database import Base


class LoanHistory(Base):
    __tablename__ = "loan_history"

    id = Column(Integer, primary_key=True, index=True)

    msme_id = Column(Integer, ForeignKey("msme_profile.id"), nullable=False)

    loan_amount = Column(Float)

    loan_type = Column(String(50))

    repayment_status = Column(String(50))

    overdue_days = Column(Integer)

    msme = relationship("MSMEProfile")