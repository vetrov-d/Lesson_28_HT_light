from HT_28.database import engine, session
from HT_28.user import User
from sqlalchemy.exc import IntegrityError

def transaction_demo():

    print("Подготовка базы данных...")

    # Очищаем таблицу
    session.query(User).delete()
    session.commit()
    session.close()

    print("Запуск транзакции с ошибкой...")


    try:
        # Добавляем двух пользователей
        user1 = User(username="user1", email="user1@mail.ru")
        user2 = User(username="user2", email="user2@mail.ru")

        session.add(user1)
        session.add(user2)

        print("Добавлены 2 пользователя")

        # Имитируем ошибку - добавляем пользователя с пустым email
        user3 = User(username="error_user", email=None)
        session.add(user3)

        print("Попытка добавить пользователя с ошибкой...")

        # Коммит должен вызвать ошибку
        session.commit()

    except IntegrityError as e:
        print(f"Ошибка целостности данных: {e}")
        session.rollback()
        print("Изменения откачены!")

    except Exception as e:
        print(f"Другая ошибка: {e}")
        session.rollback()
        print("Изменения откачены!")

    finally:
        session.close()

    # Проверяем результат
    users_count = session.query(User).count()
    session.close()

    print(f"\n Результат: в базе {users_count} пользователей")
    print("Ожидаемый результат: 0 пользователей (все изменения откатились)")

    if users_count == 0:
        print("Тест пройден! Транзакция работает корректно.")
    else:
        print("Тест не пройден! Данные не откатились.")

if __name__ == "__main__":
    transaction_demo()