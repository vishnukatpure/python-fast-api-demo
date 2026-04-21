from sqlalchemy import Column, ForeignKey,Integer,Float,String
from DatabaseConfig import Base
from sqlalchemy.orm import relationship

class PurchaseDetails(Base):
    __tablename__ = "purchase_details"

    id=Column(Integer, primary_key=True, index=True,autoincrement=True)
    product_id = Column(Integer, ForeignKey("product.id"))
    customer_id = Column(Integer, ForeignKey("customer_information.id"))    
    quantity = Column(Integer)

    product = relationship("Product", back_populates="purchase_details")
    customerInformation = relationship("CustomerInformation", back_populates="purchase_details")