from sqlalchemy import Column, Integer, String, Date

from app.database import Base


class MSMEProfile(Base):
    __tablename__ = "msme_profile"

    id = Column(Integer, primary_key=True, index=True)

    business_name = Column(String(100), nullable=False)

    owner_name = Column(String(100), nullable=False)

    business_type = Column(String(50))

    gst_number = Column(String(20), unique=True)

    pan_number = Column(String(20), unique=True)

    registration_number = Column(String(50))

    phone = Column(String(15))

    email = Column(String(100))

    address = Column(String(200))

    city = Column(String(50))

    state = Column(String(50))

    registration_date = Column(Date)