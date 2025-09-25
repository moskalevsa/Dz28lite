from task1 import session
from user import User
from database import Base, engine
from sqlalchemy.orm import sessionmaker

Session = sessionmaker(engine)
with Session() as session:
    try:
        print ("Добавление пользователей ,без ошибок --------")
        session.add_all([
            User(username="User1", email = 'user1@mail.ru'),
            User(username="User2", email = 'user2@mail.ru'),
            ])
        session.commit()
        print (f"Проверка результата добавления пользователей --------")
        users = session.query(User).all()  # Основной запрос: получение всех fdnjhjd
        for user in users:
          print(f"Пользователь: {user.username}; Почта: {user.email}")

        print (f"Добавление пользователей c ошибкой не уникальный email--------")
        print (f"Пользователь: User3, email = user1@mail.ru")
        session.add_all([
            User(username="User3", email = 'user1@mail.ru'),
        ])
    except:
        session.rollback()

with Session() as session:
    print (f"Проверка результата отката--------")
    users = session.query(User).all()  # Основной запрос: получение всех fdnjhjd
    for user in users:
        print(f"Пользователь: {user.username}; Почта: {user.email}")

