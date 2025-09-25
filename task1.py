from book import Author, Book
from database import Base, engine
from sqlalchemy.orm import sessionmaker, joinedload

Session = sessionmaker(engine)
# Пример N+1 запроса
session = Session()

print (f"Основной запрос: получение всех автьоров --------")
# Основной запрос: получение всех автьоров
authors = session.query(Author).all()  # Основной запрос: получение всех fdnjhjd

for author in authors:
    print(f"Автор: {author.name}")
    for book in author.books:
        print(f"Книга: {book.title}")

print (f"Жадная загрузка: Один запрос с JOIN для загрузки авторов и их книг --------")
# Жадная загрузка: Один запрос с JOIN для загрузки авторов и их книг
authors = session.query(Author).options(joinedload(Author.books)).all()

for author in authors:
    print(f"Автор: {author.name}")
    for book in author.books: # Заказы уже загружены, дополнительных запросов нет
        print(f"Книга: {book.title}")