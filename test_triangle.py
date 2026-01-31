import unittest
from triangle import check_triangle

class TestTriangle(unittest.TestCase):

    def test_valid_triangle(self):
        self.assertTrue(check_triangle(3, 4, 5))
        self.assertTrue(check_triangle(5, 5, 5))  # Equilateral
        self.assertTrue(check_triangle(5, 5, 8))  # Isosceles

    def test_invalid_triangle(self):
        self.assertFalse(check_triangle(1, 2, 3))  # 1 + 2 = 3 (not > 3)
        self.assertFalse(check_triangle(1, 1, 3))  # 1 + 1 < 3
        self.assertFalse(check_triangle(0, 0, 0))  # Zero sides
        self.assertFalse(check_triangle(-1, 2, 3)) # Negative side

    def test_invalid_types(self):
        self.assertFalse(check_triangle("3", 4, 5))
        self.assertFalse(check_triangle(None, 4, 5))

    def test_floats(self):
        self.assertTrue(check_triangle(3.5, 4.5, 5.5))
        self.assertFalse(check_triangle(1.1, 1.1, 3.0))

if __name__ == '__main__':
    unittest.main()
