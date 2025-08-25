from HT_28.database import session
from HT_28.book_repository import BookRepository
from HT_28.models import Author
from HT_28.models import Book

repository = BookRepository(session)

# Создаем тестовых авторов
author1 = Author(name="Александр Пушкин")
author2 = Author(name="Михаил Лермонтов")
session.add_all([author1, author2])
session.commit()

print("Авторы созданы")

# Добавляем книги через репозиторий
book1 = repository.add_book("Евгений Онегин", author1.id)
book2 = repository.add_book("Руслан и Людмила", author1.id)
book3 = repository.add_book("Герой нашего времени", author2.id)

print("Книги добавлены через репозиторий")

# Получаем книги автора
pushkin_books = repository.get_books_by_author_id(author1.id)
print(f"\n Книги Пушкина ({len(pushkin_books)}):")
for book in pushkin_books:
    print(f"   - {book.title}")


# Удаляем книгу
deleted = repository.delete_book_by_id(book3.id)
if deleted:
    print(f"\ Книга '{book3.title}' удалена")