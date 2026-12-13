
def show_menu():
    """Выводит главное меню программы."""
    print("\n--- Менеджер задач ---")
    print("1. Добавить задачу")
    print("2. Показать все задачи")
    print("3. Отметить задачу как выполненную")
    print("4. Удалить задачу")
    print("5. Выход")


def add_task(tasks):
    """Добавляет новую задачу."""
    title = input("Введите название задачи: ").strip()

    if not title:
        print("Ошибка: Название задачи не может быть пустым.")
        return

    tasks.append({"title": title, "done": False})
    print(f"Задача '{title}' успешно добавлена.")


def view_tasks(tasks):
    """Выводит список всех задач."""
    if not tasks:
        print("Список задач пуст.")
        return

    print("\nВаши задачи:")
    for i, task in enumerate(tasks, 1):
        status = "[V]" if task["done"] else "[ ]"
        print(f"{i}. {status} {task['title']}")


def mark_done(tasks):
    """Отмечает задачу выполненной."""
    if not tasks:
        print("Список задач пуст. Нечего отмечать.")
        return

    try:
        num = int(input("Введите номер задачи для отметки: "))

        if 1 <= num <= len(tasks):
            tasks[num - 1]["done"] = True
            print(f"Задача '{tasks[num - 1]['title']}' выполнена!")
        else:
            print("Ошибка: Задачи с таким номером не существует.")

    except ValueError:
        print("Ошибка: Необходимо ввести число.")


def delete_task(tasks):
    """Удаляет задачу из списка."""
    if not tasks:
        print("Список задач пуст. Нечего удалять.")
        return

    try:
        num = int(input("Введите номер задачи для удаления: "))

        if 1 <= num <= len(tasks):
            removed = tasks.pop(num - 1)
            print(f"Задача '{removed['title']}' удалена.")
        else:
            print("Ошибка: Задачи с таким номером не существует.")

    except ValueError:
        print("Ошибка: Необходимо ввести число.")


def main():
    """Главная функция программы."""
    tasks = []

    while True:
        show_menu()
        choice = input("Выберите пункт меню: ")

        if choice == '1':
            add_task(tasks)
        elif choice == '2':
            view_tasks(tasks)
        elif choice == '3':
            mark_done(tasks)
        elif choice == '4':
            delete_task(tasks)
        elif choice == '5':
            print("До свидания!")
            break
        else:
            print("Ошибка: Неверный пункт меню. Попробуйте снова.")


if __name__ == "__main__":
    main()
