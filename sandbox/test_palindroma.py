import unittest

from palindroma import is_palindrome

class TestPalindrome(unittest.TestCase):
    def test_anna(self):
        self.assertTrue(is_palindrome("Anna"))

    def test_phrase(self):
        self.assertTrue(is_palindrome("I topi non avevano nipoti"))

    def test_non_palindrome(self):
        self.assertFalse(is_palindrome("una stringa non palindroma"))

    def test_empty_string(self):
        self.assertTrue(is_palindrome(""))

if __name__ == '__main__':
    unittest.main()