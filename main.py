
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
