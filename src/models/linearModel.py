from sqlalchemy import Integer, Column, String, Numeric, DECIMAL, Float,Enum
from ..config.db import Base
from ..utils.enum import RoomType

class LinearModel(Base):
    __tablename__ = "LinearModel"
    id = Column(Integer, primary_key=True)
    lat = Column(Numeric)
    lon = Column(Numeric)
    city = Column(String)
    type = Column(Enum(RoomType),  default=RoomType.ONE_BHK)
    room = Column(String)
    window = Column(String)
    price = Column(Numeric)
    year = Column(Integer)
    month = Column(Integer)
    day = Column(Integer)
