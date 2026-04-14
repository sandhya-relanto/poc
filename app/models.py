from sqlalchemy import Column, Integer, String, Text
from .database import Base

class Signal(Base):
    __tablename__ = "signals"

    id = Column(Integer, primary_key=True, index=True)
    text = Column(Text)
    competitor = Column(String)
    intent = Column(String)
