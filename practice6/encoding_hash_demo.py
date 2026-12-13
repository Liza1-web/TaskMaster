
import base64
import hashlib

# Исходный текст
original_text = "TaskMaster Security Audit"

print("Исходный текст:")
print(original_text)

# Кодирование Base64
encoded = base64.b64encode(original_text.encode("utf-8")).decode("utf-8")

print("\nТекст в Base64:")
print(encoded)

# Обратное декодирование
decoded = base64.b64decode(encoded).decode("utf-8")

print("\nДекодированный текст:")
print(decoded)

# Вычисление SHA-256
hash_original = hashlib.sha256(
    original_text.encode("utf-8")
).hexdigest()

print("\nSHA-256 исходного текста:")
print(hash_original)

# Изменяем один символ
modified_text = "TaskMaster Security Audit!"

hash_modified = hashlib.sha256(
    modified_text.encode("utf-8")
).hexdigest()

print("\nSHA-256 изменённого текста:")
print(hash_modified)

# Сравнение хешей
print("\nХеши совпадают:", hash_original == hash_modified)
