from sqlalchemy import Column,Integer,String
from sqlalchemy.orm import relationship
from DatabaseConfig import Base

class CustomerInformation(Base):
    __tablename__ = "customer_information"

    id=Column(Integer, primary_key=True, index=True,autoincrement=True)
    name=Column(String(255))

    purchase_details = relationship("PurchaseDetails", back_populates="customerInformation")