from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from .database import Base, engine, get_db
from . import models, schemas, crud

app = FastAPI(title="Finance Data API")
Base.metadata.create_all(bind=engine)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/transactions", response_model=schemas.TransactionOut)
def create_txn(txn: schemas.TransactionIn, db: Session = Depends(get_db)):
    return crud.create_transaction(db, txn)

@app.get("/transactions", response_model=list[schemas.TransactionOut])
def list_txn(db: Session = Depends(get_db)):
    return crud.list_transactions(db)

@app.get("/reports/summary")
def summary(db: Session = Depends(get_db)):
    return crud.summary_report(db)
