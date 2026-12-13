
import sqlite3

# Создание учебной базы данных в памяти
connection = sqlite3.connect(":memory:")
cursor = connection.cursor()

# Создание таблицы пользователей
cursor.execute("""
CREATE TABLE users (
    id INTEGER PRIMARY KEY,
    username TEXT,
    email TEXT
)
""")

# Добавление вымышленных пользователей
users = [
    ("ivan", "ivan@example.test"),
    ("anna", "anna@example.test"),
    ("petr", "petr@example.test")
]

cursor.executemany(
    "INSERT INTO users (username, email) VALUES (?, ?)",
    users
)

# Безопасный параметризованный запрос
def find_user(username):
    cursor.execute(
        "SELECT id, username, email FROM users WHERE username = ?",
        (username,)
    )
    return cursor.fetchall()


# Проверка обычного имени
print("Обычный запрос:")
print(find_user("ivan"))

# Проверка несуществующего пользователя
print("\nНесуществующий пользователь:")
print(find_user("unknown"))

# Проверка строки, похожей на SQL-инъекцию
print("\nПроверка SQL-инъекции:")
print(find_user("' OR '1'='1"))

connection.close()
