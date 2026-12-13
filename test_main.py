
import unittest
from unittest.mock import patch
from main import add_task, mark_done, delete_task


class TestTaskManager(unittest.TestCase):

    @patch('builtins.input', return_value='Тестовая задача')
    @patch('builtins.print')
    def test_add_task_success(self, mock_print, mock_input):
        tasks = []
        add_task(tasks)

        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0]['title'], 'Тестовая задача')
        self.assertFalse(tasks[0]['done'])

    @patch('builtins.input', return_value=' ')
    @patch('builtins.print')
    def test_add_task_empty(self, mock_print, mock_input):
        tasks = []
        add_task(tasks)

        self.assertEqual(len(tasks), 0)

    @patch('builtins.input', return_value='1')
    @patch('builtins.print')
    def test_mark_done_success(self, mock_print, mock_input):
        tasks = [{'title': 'Задача 1', 'done': False}]
        mark_done(tasks)

        self.assertTrue(tasks[0]['done'])

    @patch('builtins.input', return_value='5')
    @patch('builtins.print')
    def test_mark_done_out_of_range(self, mock_print, mock_input):
        tasks = [{'title': 'Задача 1', 'done': False}]
        mark_done(tasks)

        self.assertFalse(tasks[0]['done'])

    @patch('builtins.input', return_value='1')
    @patch('builtins.print')
    def test_delete_task_success(self, mock_print, mock_input):
        tasks = [{'title': 'Задача 1', 'done': False}]
        delete_task(tasks)

        self.assertEqual(len(tasks), 0)


if __name__ == '__main__':
    unittest.main()
