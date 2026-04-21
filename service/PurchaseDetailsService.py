from fastapi import Depends
from sqlalchemy.orm import Session
from DatabaseConfig import get_db

from modals.PurchaseDetails import PurchaseDetails

def getAllPurchaseDetails(db: Session):
    return db.query(PurchaseDetails).all()

def getPurchaseDetailsById(id: int, db: Session):
    return db.query(PurchaseDetails).filter(PurchaseDetails.id == id).first()

def save(purchaseDetails: PurchaseDetails, db: Session):
    db.add(purchaseDetails)
    db.commit()
    db.refresh(purchaseDetails)
    return purchaseDetails