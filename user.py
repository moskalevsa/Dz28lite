from sqlalchemy import create_engine, Column, Integer, String, ForeignKey
from database import Base, engine

# Определение моделей
class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True)
    username = Column(String)
    email = Column(String, unique= True)

Base.metadata.create_all(engine)

