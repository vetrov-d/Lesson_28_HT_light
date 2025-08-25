from HT_28.database import session
from HT_28.order import Order


def test_orders_table():
    """Тестирование работы с таблицей orders"""

    try:
        # Очищаем таблицу
        session.query(Order).delete()
        session.commit()

        # Добавляем тестовые заказы
        orders = [
            Order(product_name="Сердце пармы", quantity=1),
            Order(product_name="Талисман", quantity=2),
            Order(product_name="Вегетация", quantity=1),
        ]

        session.add_all(orders)
        session.commit()

        # Проверяем добавление
        orders_count = session.query(Order).count()
        print(f" Добавлено заказов: {orders_count}")

        # Показываем заказы
        all_orders = session.query(Order).all()
        print("\n СПИСОК ЗАКАЗОВ:")
        for order in all_orders:
            print(f"   - {order.product_name}: {order.quantity} шт.")


    except Exception as e:
        print(f" Ошибка: {e}")
        session.rollback()
    finally:
        session.close()


if __name__ == "__main__":
    test_orders_table()