from sqlalchemy.orm import Session
from DatabaseConfig import get_db
from fastapi import Depends

from fastapi import APIRouter;
from dto.CustomerInformationDTO import CustomerInformationDTO
import modals.CustomerInformation
import service.CustomerInformationService as customerService


router = APIRouter(prefix="/customer", tags=["Customer Information"])

@router.get("")
def getAllCustomers(db: Session = Depends(get_db)):
    return customerService.getAll(db)

@router.get("/{id}")
def getById(id:int,db: Session = Depends(get_db)):
    return customerService.findById(id,db)
 
@router.post("") 
def addCustomer(customerDTO:CustomerInformationDTO,db: Session = Depends(get_db)):
    product = modals.CustomerInformation.CustomerInformation(**customerDTO.model_dump())
    return customerService.save(product,db)

@router.put("")
def updateCustomer(id:int, customerDTO:CustomerInformationDTO,db: Session = Depends(get_db)):
    return customerService.update(id,customerDTO,db)

@router.delete("")
def deleteCustomer(id:int,db: Session = Depends(get_db)):
    return customerService.delete(id,db)
