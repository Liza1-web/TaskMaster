
def show_menu():
    """Выводит главное меню программы."""
    print("\n--- Менеджер задач ---")
    print("1. Добавить задачу")
    print("2. Показать все задачи")
    print("3. Отметить задачу как выполненную")
    print("4. Удалить задачу")
    print("5. Справка")
    print("6. Выход")


def show_help():
    """Выводит справочную информацию."""
    print("\n--- Справка TaskMaster ---")
    print("1 — добавить новую задачу")
    print("2 — показать список задач")
    print("3 — отметить задачу как выполненную")
    print("4 — удалить задачу")
    print("5 — показать справку")
    print("6 — выйти из программы")


def add_task(tasks):
    """Добавляет новую задачу."""
    title = input("Введите название задачи: ").strip()

    if not title:
        print("Ошибка: название задачи не может быть пустым.")
        return

    tasks.append({
        'title': title,
        'done': False
    })
    print("Задача успешно добавлена!")


def view_tasks(tasks):
    """Показывает список задач."""
    if not tasks:
        print("Список задач пуст.")
        return

    print("\n--- Список задач ---")
    for i, task in enumerate(tasks, start=1):
        status = "Выполнена" if task['done'] else "Не выполнена"
        print(f"{i}. {task['title']} — {status}")


def mark_done(tasks):
    """Отмечает задачу как выполненную."""
    if not tasks:
        print("Нет задач для выполнения.")
        return

    view_tasks(tasks)

    try:
        number = int(input("Введите номер задачи: "))
    except ValueError:
        print("Ошибка: введите число.")
        return

    if 1 <= number <= len(tasks):
        tasks[number - 1]['done'] = True
        print("Задача отмечена как выполненная.")
    else:
        print("Ошибка: неверный номер задачи.")


def delete_task(tasks):
    """Удаляет задачу."""
    if not tasks:
        print("Нет задач для удаления.")
        return

    view_tasks(tasks)

    try:
        number = int(input("Введите номер задачи для удаления: "))
    except ValueError:
        print("Ошибка: введите число.")
        return

    if 1 <= number <= len(tasks):
        removed = tasks.pop(number - 1)
        print(f"Задача «{removed['title']}» удалена.")
    else:
        print("Ошибка: неверный номер задачи.")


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
            show_help()
        elif choice == '6':
            print("До свидания!")
            break
        else:
            print("Ошибка: Неверный пункт меню. Попробуйте снова.")


if __name__ == "__main__":
    main()

def show_menu():
    """Выводит главное меню программы."""
    print("\n--- Менеджер задач ---")
    print("1. Добавить задачу")
    print("2. Показать все задачи")
    print("3. Отметить задачу как выполненную")
    print("4. Удалить задачу")
    print("5. Справка")
    print("6. Выход")


def show_help():
    """Выводит справочную информацию."""
    print("\n--- Справка TaskMaster ---")
    print("1 — добавить новую задачу")
    print("2 — показать список задач")
    print("3 — отметить задачу как выполненную")
    print("4 — удалить задачу")
    print("5 — показать справку")
    print("6 — выйти из программы")
    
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
            show_help()
        elif choice == '6':
            print("До свидания!")
            break
        else:
            print("Ошибка: Неверный пункт меню. Попробуйте снова.")


if __name__ == "__main__":
    main()
