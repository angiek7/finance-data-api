from sqlalchemy.orm import Session
from sqlalchemy import func
from . import models, schemas

def create_transaction(db: Session, txn: schemas.TransactionIn):
    obj = models.Transaction(type=txn.type, amount=txn.amount, currency=txn.currency)
    db.add(obj); db.commit(); db.refresh(obj)
    return obj

def list_transactions(db: Session):
    return db.query(models.Transaction).order_by(models.Transaction.id.desc()).all()

def summary_report(db: Session):
    rows = (
        db.query(models.Transaction.type, func.count(models.Transaction.id), func.sum(models.Transaction.amount))
          .group_by(models.Transaction.type)
          .all()
    )
    return [{"type": r[0], "count": int(r[1]), "total": float(r[2] or 0)} for r in rows]
