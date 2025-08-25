from HT_28.database import engine, session
from HT_28.models import Base
from HT_28.models import Author
from HT_28.models import Book
from HT_28.user import User
from HT_28.order import Order
from sqlalchemy.orm import joinedload

def init_database():
    """Инициализация базы данных"""
    print("Создание таблиц...")
    Base.metadata.create_all(bind=engine)
    print("Таблицы созданы успешно!")


def populate_database():
    # Очищаем таблицы
    session.query(Book).delete()
    session.query(Author).delete()

    # Создаем авторов
    author1 = Author(name="Стивен Кинг")
    author2 = Author(name="Алексей Иванов")

    # Создаем книги
    book1 = Book(title="Талисман", author=author1)
    book2 = Book(title="Сияние", author=author1)
    book3 = Book(title="Сердце Пармы", author=author2)
    book4 = Book(title="Вегетация", author=author2)

    # Добавляем в сессию и коммитим
    session.add_all([author1, author2, book1, book2, book3, book4])
    session.commit()

if __name__ == "__main__":

    # Создаем таблицы
  init_database()


# Заполняем базу
  populate_database()

# 1. ЗАПРОС С ЛЕНИВОЙ ЗАГРУЗКОЙ (Lazy Loading)
  print("=== ЛЕНИВАЯ ЗАГРУЗКА ===")

# Получаем всех авторов
  authors = session.query(Author).all()

  for author in authors:
    print(f"\nАвтор: {author.name}")
    print("Книги:")
    for book in author.books:
        print(f"  - {book.title}")

# 2. ЗАПРОС С ЖАДНОЙ ЗАГРУЗКОЙ (Eager Loading с joinedload)
  print("\n=== ЖАДНАЯ ЗАГРУЗКА (joinedload) ===")

  authors_with_books = session.query(Author).options(joinedload(Author.books)).all()

  for author in authors_with_books:
    print(f"\nАвтор: {author.name}")
    print("Книги:")
    for book in author.books:
        print(f"  - {book.title}")

# Закрываем сессию
  session.close()




