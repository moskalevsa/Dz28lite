# Task 4 миграции

from database import Base, engine
from sqlalchemy import Column, Integer, String, DATETIME
from sqlalchemy.orm import declarative_base

class Order(Base):
    __tablename__ = 'order'  # Имя таблицы в базе данных

    id = Column(Integer, primary_key=True)  # Первичный ключ
    product_name = Column(String, nullable=False)  # Имя пользователя (не может быть NULL)
    quantity = Column(Integer)
    created_at = Column(DATETIME)


