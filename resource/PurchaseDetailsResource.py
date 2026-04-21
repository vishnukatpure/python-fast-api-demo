from sqlalchemy.orm import Session
from DatabaseConfig import get_db
from fastapi import Depends

from fastapi import APIRouter;
from DatabaseConfig import engine
from dto.PurchaseDetailsDTO import PurchaseDetailsDTO
import modals.PurchaseDetails
from service.PurchaseDetailsService import * 

router = APIRouter(prefix="/purchase-details", tags=["Purchase Details"])

@router.get("", response_model=list[PurchaseDetailsDTO])
def getAll(db: Session = Depends(get_db)):
    return getAllPurchaseDetails(db)

@router.get("/{id}", response_model=PurchaseDetailsDTO)
def getById(id: int, db: Session = Depends(get_db)):
    return getPurchaseDetailsById(id, db)

@router.post("", response_model=PurchaseDetailsDTO)
def create(purchaseDetails:PurchaseDetailsDTO,db: Session = Depends(get_db)):
    purchaseDetailsOb = PurchaseDetails(
        product_id=purchaseDetails.product.id,
        customer_id=purchaseDetails.customerInformation.id,
        quantity=purchaseDetails.quantity
    )
    return save(purchaseDetailsOb,db)