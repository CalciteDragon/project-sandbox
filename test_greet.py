import unittest
from greet import greet


class GreetTests(unittest.TestCase):
    def test_greets_by_name(self):
        self.assertEqual(greet("Sam"), "Hi, Sam!")

    def test_greets_friend_when_name_is_empty(self):
        self.assertEqual(greet(''), 'Hi, friend!')


if __name__ == "__main__":
    unittest.main()
