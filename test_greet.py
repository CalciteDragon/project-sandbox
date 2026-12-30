import unittest
from greet import greet


class GreetTests(unittest.TestCase):
    def test_greets_by_name(self):
        self.assertEqual(greet("Sam"), "Hello, Sam!")


if __name__ == "__main__":
    unittest.main()
