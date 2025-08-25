from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# Создаем движок базы данных
DATABASE_URL = "sqlite:///./library.db"
engine = create_engine(
    DATABASE_URL,
    echo=True,  # Показывать SQL запросы в консоли
)

# Создаем фабрику сессий
Session = sessionmaker(bind=engine)
session = Session()