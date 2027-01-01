import unittest
from greet import greet


class GreetTests(unittest.TestCase):
    def test_greets_by_name(self):
        self.assertEqual(greet("Sam"), "Hi, Sam!")

    def test_greets_in_spanish(self):
        self.assertEqual(greet("Sam", language="es"), "¡Hola, Sam!")

    def test_unsupported_language_raises_value_error(self):
        with self.assertRaises(ValueError):
            greet("Sam", language="xx")


if __name__ == "__main__":
    unittest.main()
