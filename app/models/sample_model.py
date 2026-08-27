from sqlalchemy import Column, Integer, String
from app.database.connection import Base

class SampleModel(Base):
    __tablename__ = "sample"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    description = Column(String, nullable=True)
