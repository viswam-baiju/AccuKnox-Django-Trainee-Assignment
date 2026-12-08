
from django.test import SimpleTestCase

from .rectangle import Rectangle


class RectangleTest(SimpleTestCase):

    def test_rectangle_initialization(self):

        rectangle = Rectangle(10, 5)

        self.assertEqual(rectangle.length, 10)
        self.assertEqual(rectangle.width, 5)

    def test_rectangle_iteration(self):

        rectangle = Rectangle(10, 5)

        result = list(rectangle)

        expected_result = [
            {'length': 10},
            {'width': 5}
        ]

        self.assertEqual(result, expected_result)

    def test_rectangle_iteration_order(self):

        rectangle = Rectangle(20, 8)

        iterator = iter(rectangle)

        self.assertEqual(next(iterator), {'length': 20})
        self.assertEqual(next(iterator), {'width': 8})

        with self.assertRaises(StopIteration):
            next(iterator)

