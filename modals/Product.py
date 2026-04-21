from sqlalchemy import Column,Integer,Float,String
from sqlalchemy.orm import relationship
from DatabaseConfig import Base

class Product(Base):
    __tablename__ = "product"

    id=Column(Integer, primary_key=True, index=True,autoincrement=True)
    name=Column(String(255))
    description=Column(String(255))
    price=Column(Float)
    quantity=Column(Integer)

    purchase_details = relationship("PurchaseDetails", back_populates="product")