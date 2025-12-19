from sqlalchemy import Column, Integer, String, ForeignKey, Enum, Date,DateTime

from ..config.db import Base
from ..utils.enum import bookingType
from datetime import datetime

class Booking(Base):
    __tablename__ = 'booking'
    id = Column(Integer, primary_key=True)
    userId = Column(Integer, ForeignKey('users.id'))
    bookingId = Column(String)
    status = Column(Enum(bookingType),default=bookingType.pending)
    amount = Column(Integer)
    startDate = Column(Date)
    endDate = Column(Date)
    paymentId = Column(Integer)
    transactionId = Column(String)
    serviceId = Column(String)
    serviceProviderId = Column(String)
    createdAt = Column(DateTime, default=datetime.utcnow)  # auto insert
    updatedAt = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)  # auto update

