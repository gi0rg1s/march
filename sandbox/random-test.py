import unittest
from randomNumber import get_random_number

class TestRandomNumber(unittest.TestCase):

    def test_random_number_min_max(self):
        """Testa che il numero sia tra i valori min e max."""
        min_val, max_val = 1, 10
        result = get_random_number(min_val, max_val)
        self.assertGreaterEqual(result, min_val)
        self.assertLessEqual(result, max_val)

    def test_random_number_same_values(self):
        """Testa che il numero sia uguale quando min e max sono uguali."""
        result = get_random_number(5, 5)
        self.assertEqual(result, 5)

    def test_random_number_negative_range(self):
        """Testa che il numero sia tra valori negativi."""
        result = get_random_number(-5, -1)
        self.assertGreaterEqual(result, -5)
        self.assertLessEqual(result, -1)

    def test_random_number_positive_negative_range(self):
        """Testa che il numero sia tra valori positivi e negativi."""
        result = get_random_number(-10, 5)
        self.assertGreaterEqual(result, -10)
        self.assertLessEqual(result, 5)

    def test_random_number_large_range(self):
        """Testa che il numero sia tra valori grandi."""
        result = get_random_number(100, 200)
        self.assertGreaterEqual(result, 100)
        self.assertLessEqual(result, 200)

if __name__ == "__main__":
    unittest.main()
