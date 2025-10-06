from sqlalchemy import Column, Integer, String, Numeric, DateTime, func
from .database import Base

class Transaction(Base):
    __tablename__ = "transactions"
    id = Column(Integer, primary_key=True, index=True)
    type = Column(String(20), index=True)  # deposit, withdraw, transfer
    amount = Column(Numeric(12,2))
    currency = Column(String(3), default="USD")
    created_at = Column(DateTime, server_default=func.now())
