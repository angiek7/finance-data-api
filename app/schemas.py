from pydantic import BaseModel, Field
from decimal import Decimal

class TransactionIn(BaseModel):
    type: str = Field(..., pattern="^(deposit|withdraw|transfer)$")
    amount: Decimal
    currency: str = "USD"

class TransactionOut(TransactionIn):
    id: int
    class Config:
        from_attributes = True
