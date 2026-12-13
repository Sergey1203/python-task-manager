STATUS_DONE = "[Выполнена]"
STATUS_PENDING = "[В работе]"

def _get_index_or_raise(tasks: list[dict], task_number: int) -> int:
    """Проверяет номер задачи и возвращает её индекс в списке (от 0)."""
    if task_number < 1 or task_number > len(tasks):
        raise IndexError(f"Задачи с номером {task_number} не существует.")
    return task_number - 1

def create_task(tasks: list[dict], title: str) -> dict:
    """Создаёт и добавляет новую задачу в список (бизнес-логика)."""
    clean_title = title.strip()
    if not clean_title:
        raise ValueError("Название задачи не может быть пустым.")
    task = {"title": clean_title, "completed": False}
    tasks.append(task)
    return task

def mark_task_completed(tasks: list[dict], task_number: int) -> bool:
    """Отмечает задачу выполненной. Возвращает False, если она уже выполнена."""
    index = _get_index_or_raise(tasks, task_number)
    if tasks[index]["completed"]:
        return False
    tasks[index]["completed"] = True
    return True

def remove_task(tasks: list[dict], task_number: int) -> dict:
    """Удаляет задачу по номеру и возвращает её словарь."""
    index = _get_index_or_raise(tasks, task_number)
    return tasks.pop(index)

def display_menu() -> None:
    """Выводит главное меню программы в консоль."""
    print("\n=== КОНСОЛЬНЫЙ МЕНЕДЖЕР ЗАДАЧ ===")
    print("1. Показать список задач")
    print("2. Добавить новую задачу")
    print("3. Отметить задачу выполненной")
    print("4. Удалить задачу")
    print("5. Выйти из программы")
    print("6. Помощь")

def show_tasks(tasks: list[dict]) -> None:
    """Отображает текущий список задач с номером, названием и статусом."""
    print("\n--- СПИСОК ЗАДАЧ ---")
    if not tasks:
        print("Список задач пока пуст.")
        return

    for index, task in enumerate(tasks, start=1):
        status = STATUS_DONE if task["completed"] else STATUS_PENDING
        print(f"{index}. {status} {task['title']}")

def add_task(tasks: list[dict]) -> None:
    """Запрашивает название и добавляет новую задачу в список."""
    title = input("Введите название задачи: ")
    try:
        task = create_task(tasks, title)
        print(f"Задача '{task['title']}' успешно добавлена.")
    except ValueError as err:
        print(f"Ошибка: {err}")

def get_valid_task_index(tasks: list[dict], prompt: str) -> int | None:
    """Запрашивает номер задачи у пользователя и возвращает его (от 1)."""
    user_input = input(prompt).strip()
    if not user_input.isdigit():
        print("Ошибка: необходимо ввести целое положительное число.")
        return None
    return int(user_input)

def complete_task(tasks: list[dict]) -> None:
    """Отмечает выбранную задачу как выполненную через консоль."""
    if not tasks:
        print("Список задач пока пуст.")
        return
    show_tasks(tasks)
    task_number = get_valid_task_index(tasks, "Введите номер выполненной задачи: ")
    if task_number is None:
        return
    try:
        changed = mark_task_completed(tasks, task_number)
        if not changed:
            print("Эта задача уже отмечена как выполненная.")
        else:
            print(f"Задача '{tasks[task_number - 1]['title']}' отмечена как выполненная!")
    except IndexError as err:
        print(f"Ошибка: {err}")

def delete_task(tasks: list[dict]) -> None:
    """Удаляет выбранную задачу из списка через консоль."""
    if not tasks:
        print("Список задач пока пуст.")
        return
    show_tasks(tasks)
    task_number = get_valid_task_index(tasks, "Введите номер задачи для удаления: ")
    if task_number is None:
        return
    try:
        removed_task = remove_task(tasks, task_number)
        print(f"Задача '{removed_task['title']}' удалена.")
    except IndexError as err:
        print(f"Ошибка: {err}")

def show_help() -> None:
    """Выводит краткую справку по командам менеджера задач."""
    print("\n--- СПРАВКА ---")
    print("1 - показать все текущие задачи и их статус;")
    print("2 - добавить новую задачу по названию;")
    print("3 - отметить задачу выполненной по её номеру;")
    print("4 - удалить задачу по её номеру;")
    print("5 - выйти из программы.")

def main() -> None:
    """Основной цикл работы программы."""
    tasks: list[dict] = []

    while True:
        display_menu()
        choice = input("Выберите пункт меню (1-6): ").strip()

        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            complete_task(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            print("Работа программы завершена. До свидания!")
            break
        elif choice == "6":
            show_help()
        else:
            print("Ошибка: неверный пункт меню. Введите число от 1 до 6.")

if __name__ == "__main__":
    main()
