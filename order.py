from sqlalchemy import Column, Integer, String, DATETIME, Float, FLOAT
from database import Base, engine
from sqlalchemy.orm import sessionmaker, declarative_base, relationship

# Определение моделей
class Order(Base):
    __tablename__ = 'order'
    id = Column(Integer, primary_key=True)
    product_name = Column(String)
    quantity = Column(Integer)
    #created_at = Column(DATETIME)
    price = Column(FLOAT)

