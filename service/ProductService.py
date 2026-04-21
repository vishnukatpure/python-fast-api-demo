from fastapi import Depends
from sqlalchemy.orm import Session
from DatabaseConfig import get_db

from modals.Product import Product
from dto.ProductDTO import ProductDTO

def getAll(db: Session):
    return db.query(Product).all()


def save(product: Product, db: Session):
    db.add(product)
    db.commit()
    db.refresh(product)
    return product

def update(id:int, productDTO: ProductDTO, db: Session):
    product= findById(id)
    if product:
        product.name = productDTO.name
        product.description=productDTO.description
        product.quantity=productDTO.quantity
        product.price=productDTO.price
        db.commit()
        db.refresh(product)
        return product
    return "Not Found"

def delete(id:int, db: Session):
    product= findById(id)
    if product:
        db.delete(product)
        db.commit()

        return "Deleted Successfully"

def findById(id: int,db: Session):
    return db.query(Product).filter(Product.id == id).first()