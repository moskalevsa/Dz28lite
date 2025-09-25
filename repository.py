from book import Author, Book

class AuthorRepository:
    def __init__(self, session):
        self.session = session

    def get_by_id(self, author_id):
        return self.session.query(Author).filter(author.id == author_id).first()

    def get_all(self):
        return self.session.query(Author).all()

    def add(self, author):
        self.session.add(author)
        self.session.commit()

    def delete(self, author):
        self.session.delete(book)
        self.session.commit()

class BookRepository:
    def __init__(self, session):
        self.session = session

    def get_by_id(self, book_id):
        return self.session.query(Book).filter(Book.id == book_id).first()

    def get_all(self):
        return self.session.query(Book).all()

    def add(self, book):
        self.session.add(book)
        self.session.commit()

    def delete(self, book):
        self.session.delete(book)
        self.session.commit()


