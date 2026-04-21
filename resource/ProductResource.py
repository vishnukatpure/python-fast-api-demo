from sqlalchemy.orm import Session
from DatabaseConfig import get_db
from fastapi import Depends

from fastapi import APIRouter;
from dto.ProductDTO import ProductDTO
import modals.Product
from service.ProductService import * 

router = APIRouter(prefix="/products", tags=["Products"])

@router.get("")
def getAllProducts(db: Session = Depends(get_db)):
    return getAll(db)

@router.get("/{id}")
def getById(id:int,db: Session = Depends(get_db)):
    return findById(id,db)
 
@router.post("") 
def addProduct(productDTO:ProductDTO,db: Session = Depends(get_db)):
    product = modals.Product.Product(**productDTO.model_dump())
    return save(product,db)

@router.put("")
def updateProduct(id:int, productDTO:ProductDTO,db: Session = Depends(get_db)):
    return update(id,productDTO,db)

@router.delete("")
def deleteProduct(id:int,db: Session = Depends(get_db)):
    return delete(id,db)
