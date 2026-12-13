import unittest
from main import create_task, mark_task_completed, remove_task


class TestTaskManager(unittest.TestCase):
    def setUp(self) -> None:
        self.tasks = []

    def test_create_valid_task(self) -> None:
        task = create_task(self.tasks, "Сдать практику")
        self.assertEqual(len(self.tasks), 1)
        self.assertEqual(task["title"], "Сдать практику")
        self.assertFalse(task["completed"])

    def test_create_empty_task_raises_error(self) -> None:
        with self.assertRaises(ValueError):
            create_task(self.tasks, "   ")

    def test_mark_task_completed(self) -> None:
        create_task(self.tasks, "Тестовая задача")
        result = mark_task_completed(self.tasks, 1)
        self.assertTrue(result)
        self.assertTrue(self.tasks[0]["completed"])

    def test_remove_valid_task(self) -> None:
        create_task(self.tasks, "Задача на удаление")
        removed = remove_task(self.tasks, 1)
        self.assertEqual(removed["title"], "Задача на удаление")
        self.assertEqual(len(self.tasks), 0)

    def test_remove_invalid_index_raises_error(self) -> None:
        create_task(self.tasks, "Единственная задача")
        with self.assertRaises(IndexError):
            remove_task(self.tasks, 5)

    def test_zero_index_raises_error(self) -> None:
        create_task(self.tasks, "Единственная задача")
        with self.assertRaises(IndexError):
            remove_task(self.tasks, 0)


if __name__ == "__main__":
    unittest.main()
