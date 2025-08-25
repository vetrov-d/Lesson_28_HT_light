from typing import List, Optional
from sqlalchemy.orm import Session, joinedload
from HT_28.models import Book
from HT_28.models import Author


class BookRepository:
    def __init__(self, session: Session):
        self.session = session

    def add_book(self, title: str, author_id: int) -> Book:
        """Добавление новой книги"""
        try:
            book = Book(title=title, author_id=author_id)
            self.session.add(book)
            self.session.commit()
            self.session.refresh(book)
            return book
        except Exception as e:
            self.session.rollback()
            raise e

    def get_books_by_author_id(self, author_id: int) -> List[Book]:
        """Получение всех книг автора по его id"""
        return self.session.query(Book) \
            .filter(Book.author_id == author_id) \
            .options(joinedload(Book.author)) \
            .all()

    def get_book_by_id(self, book_id: int) -> Optional[Book]:
        """Получение книги по id"""
        return self.session.query(Book) \
            .filter(Book.id == book_id) \
            .options(joinedload(Book.author)) \
            .first()

    def delete_book_by_id(self, book_id: int) -> bool:
        """Удаление книги по id"""
        book = self.get_book_by_id(book_id)
        if book:
            self.session.delete(book)
            self.session.commit()
            return True
        return False


