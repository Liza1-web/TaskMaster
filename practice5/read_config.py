import json

with open("practice5/config/project.json", "r", encoding="utf-8") as file:
    config = json.load(file)

print("Название проекта:", config["name"])
print("Версия:", config["version"])
print("Количество функций:", len(config["features"]))
