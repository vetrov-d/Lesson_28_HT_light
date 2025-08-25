import os
import sys
from HT_28.database import engine, session
from HT_28.models import Base
from HT_28.order import Order

print("Текущая рабочая директория:", os.getcwd())
print("\nsys.path:")
for i, path in enumerate(sys.path):
    print(f"{i}: {path}")

# Пробуем импортировать модель
try:
    from HT_28.order import Order
    print("\n✅ Модель Order успешно импортирована!")
except ImportError as e:
    print(f"\n❌ Ошибка импорта: {e}")

from HT_28.database import engine, session
from HT_28.models import Base
from HT_28.order import Order



Base.metadata.create_all(bind=engine)
print("Таблица orders создана")