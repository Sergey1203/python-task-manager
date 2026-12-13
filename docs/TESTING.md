# Инструкция по тестированию (TESTING.md)

Для проверки стабильности **TaskManager CLI** используются автоматические модульные тесты на базе встроенного фреймворка Python `unittest` (файл `test_main.py`).

## Какие функции проверяются тестами
Модульные тесты изолированно проверяют функции бизнес-логики из `main.py` (без консольного ввода `input()`):
- `create_task(tasks, title)` — создание задачи с корректным названием и отклонение пустых/пробельных строк (`ValueError`).
- `mark_task_completed(tasks, task_number)` — перевод задачи в статус `completed = True`.
- `remove_task(tasks, task_number)` — удаление существующей задачи и генерация исключения `IndexError` при обращении к несуществующему индексу или нулю (`0`).

## Запуск автоматических тестов
Из корневой папки репозитория выполните команду:
```bash
python -m unittest -v
```

### Ожидаемый результат
В терминале отобразится список всех 6 тестов со статусом `ok` и итоговая строка `OK`:
```text
test_create_empty_task_raises_error (test_main.TestTaskManager) ... ok
test_create_valid_task (test_main.TestTaskManager) ... ok
test_mark_task_completed (test_main.TestTaskManager) ... ok
test_remove_invalid_index_raises_error (test_main.TestTaskManager) ... ok
test_remove_valid_task (test_main.TestTaskManager) ... ok
test_zero_index_raises_error (test_main.TestTaskManager) ... ok
----------------------------------------------------------------------
Ran 6 tests in 0.001s

OK
```

### Что делать, если тест завершился ошибкой (`FAILED` или `ERROR`)
1. Изучите трассировку стека (`Traceback`), которую выводит `unittest` — в ней указаны имя упавшего теста, номер строки и расхождение между ожидаемым и фактическим значением.
2. Проверьте последние изменения в `main.py` с помощью `git diff`.
3. Исправьте логическую ошибку в функции и повторно запустите `python -m unittest -v` до получения статуса `OK`.

## Примеры тестовых сценариев

| Тест-метод | Входные данные | Ожидаемый результат | Фактический результат |
|---|---|---|---|
| `test_create_valid_task` | `tasks = []`, `title = "Сдать практику"` | В список добавлен словарь `{"title": "Сдать практику", "completed": False}` | Задача добавлена, статус `ok` |
| `test_create_empty_task_raises_error` | `tasks = []`, `title = "   "` | Выбрасывается исключение `ValueError` | Исключение перехвачено, статус `ok` |
| `test_zero_index_raises_error` | `tasks = [{"title": "Единственная задача", ...}]`, `task_number = 0` | Выбрасывается исключение `IndexError` (защита от удаления последнего элемента по индексу `-1`) | Исключение перехвачено, статус `ok` |
