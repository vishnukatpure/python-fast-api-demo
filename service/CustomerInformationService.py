from sqlalchemy.orm import Session
from modals.CustomerInformation import CustomerInformation
from dto.CustomerInformationDTO import CustomerInformationDTO


def getAll(db: Session):
    return db.query(CustomerInformation).all()


def findById(id: int, db: Session):
    return db.query(CustomerInformation).filter(CustomerInformation.id == id).first()


def save(customer: CustomerInformation, db: Session):
    db.add(customer)
    db.commit()
    db.refresh(customer)
    return customer


def update(id: int, customerInformationDTO: CustomerInformationDTO, db: Session):
    customer = findById(id, db)   # ✅ pass db

    if customer:
        customer.name = customerInformationDTO.name
        db.commit()
        db.refresh(customer)
        return customer

    return "Not Found"


def delete(id: int, db: Session):
    customer = findById(id, db)   # ✅ pass db

    if customer:
        db.delete(customer)
        db.commit()
        return "Deleted Successfully"

    return "Not Found"