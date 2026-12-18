from sqlalchemy import Column, Integer, String, Numeric
from app.database import Base

class Customer(Base):
    __tablename__ = 'customers'
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    city = Column(String, nullable=False)
    amount = Column(Numeric(12, 2), nullable=False)
