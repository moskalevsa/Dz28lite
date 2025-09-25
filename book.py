from sqlalchemy import Column, Integer, String
from database import Base, engine
from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import sessionmaker, declarative_base, relationship


class Author(Base):
    __tablename__ = 'author'  # Имя таблицы в базе данных

    id = Column(Integer, primary_key=True)  # Первичный ключ
    name = Column(String, nullable=False)  # Имя пользователя (не может быть NULL)
    books = relationship("Book", back_populates="author")

class Book(Base):
    __tablename__ = 'book'  # Имя таблицы в базе данных

    id = Column(Integer, primary_key=True, autoincrement=True)  # Первичный ключ
    title = Column(String, nullable=False)  # Название (не может быть NULL)
    author_id = Column(Integer, ForeignKey('author.id'))

    author = relationship("Author", back_populates="books")


Base.metadata.create_all(engine)


