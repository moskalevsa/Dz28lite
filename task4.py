from repository import AuthorRepository,  BookRepository
from book import Author, Book
from database import Base, engine
from sqlalchemy.orm import sessionmaker, joinedload
# Использование репозитория

Session = sessionmaker(engine)

print(f"Добаление автора и двух книг------------------")
with Session() as session:
    auth_repo = AuthorRepository(session)
    book_repo = BookRepository(session)
    new_author = Author(name = 'Гвор')
    auth_repo.add(new_author)
    new_book1 = Book (title  = 'Пешки назад не ходят', author_id = new_author.id)
    new_book2 = Book (title  = 'Они первые начали', author_id = new_author.id)
    book_repo.add(new_book1)
    book_repo.add(new_book2)

print(f"Печать авторов и книгг------------------ ")

with Session() as session:
    auth_repo = AuthorRepository(session)
    authors = auth_repo.get_all()
    for author in authors:
        print(f"Автор: {author.name}")
    for book in author.books:
        print(f"Книга: {book.title}")