from sqlalchemy import Column, Integer, String, create_engine
from sqlalchemy.orm import sessionmaker, declarative_base, relationship

Base = declarative_base()
# Создание подключения
engine = create_engine('sqlite:///example.db', echo = True)