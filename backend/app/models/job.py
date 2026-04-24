from sqlalchemy import Column, Integer, String, Float
from app.db.session import Base

class Job(Base):
    __tablename__ = "jobs"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    description = Column(String)
    pay = Column(Integer)

    # NEW
    latitude = Column(Float)
    longitude = Column(Float)