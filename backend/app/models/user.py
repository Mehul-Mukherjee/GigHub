from sqlalchemy import Column, Integer, String, Float
from app.db.session import Base


class User(Base):
    __tablename__ = "users"

    # -------------------------
    # CORE IDENTITY
    # -------------------------
    id = Column(Integer, primary_key=True, index=True)

    name = Column(String, nullable=False)

    # IMPORTANT: make login consistent
    email = Column(String, unique=True, index=True, nullable=False)

    # hashed password only
    password = Column(String, nullable=False)

    role = Column(String, nullable=False)  # worker | employer

    # -------------------------
    # GEO LOCATION (GigHub core USP)
    # -------------------------
    latitude = Column(Float, nullable=True)
    longitude = Column(Float, nullable=True)

    # -------------------------
    # FUTURE-READY FIELDS (DO NOT REMOVE LATER)
    # -------------------------

    # verification / KYC (Signzy / HyperVerge)
    is_verified = Column(Integer, default=0)  # 0 = false, 1 = true

    # trust system (Uber-like rating layer later)
    rating = Column(Float, default=0.0)

    # account lifecycle
    is_active = Column(Integer, default=1)