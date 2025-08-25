from sqlalchemy import Column, Integer, String, DateTime, Float
from sqlalchemy.sql import func
from HT_28.models import Base


class Order(Base):
    __tablename__ = 'orders'

    id = Column(Integer, primary_key=True, index=True)
    product_name = Column(String(100), nullable=False)
    quantity = Column(Integer, nullable=False, default=1)
    price = Column(Float, nullable=False, default=0.0)
    #created_at = Column(DateTime, server_default=func.now())

    def __repr__(self):
        return f"<Order(id={self.id}, product='{self.product_name}', quantity={self.quantity}, price={self.price})>"