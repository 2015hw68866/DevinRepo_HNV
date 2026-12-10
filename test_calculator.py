import unittest

from calculator import add, calculate, divide, multiply, parse_input, subtract


class TestOperations(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2, 3), 5)

    def test_subtract(self):
        self.assertEqual(subtract(10, 4), 6)

    def test_multiply(self):
        self.assertEqual(multiply(3, 7), 21)

    def test_divide(self):
        self.assertEqual(divide(9, 2), 4.5)

    def test_divide_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            divide(1, 0)


class TestCalculate(unittest.TestCase):
    def test_dispatch(self):
        self.assertEqual(calculate(2, "+", 3), 5)
        self.assertEqual(calculate(2, "-", 3), -1)
        self.assertEqual(calculate(2, "*", 3), 6)
        self.assertEqual(calculate(6, "/", 3), 2)

    def test_invalid_operator(self):
        with self.assertRaises(ValueError):
            calculate(1, "%", 2)


class TestParseInput(unittest.TestCase):
    def test_valid(self):
        self.assertEqual(parse_input("3 + 4"), (3.0, "+", 4.0))

    def test_malformed(self):
        for bad in ["", "1 +", "1 + 2 3", "a + b"]:
            with self.assertRaises(ValueError, msg=bad):
                parse_input(bad)


if __name__ == "__main__":
    unittest.main()
