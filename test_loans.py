"""Unit tests for loans.py.

Run from this folder:  python -m unittest -v      (Windows: py -3 -m unittest -v)
"""
import unittest
from datetime import date

import loans


class DueDateTests(unittest.TestCase):
    def test_due_date_is_fourteen_days_after_borrowing(self):
        self.assertEqual(loans.due_date(date(2026, 3, 2)), date(2026, 3, 16))


class ShelfCodeTests(unittest.TestCase):
    def test_leading_the_is_ignored(self):
        self.assertEqual(loans.shelf_code("The Sample River"), "SAM")


# TODO: add at least four more tests. Give each test a name that says what it checks.
#   - can_borrow just below the limit and exactly at the limit (boundary values)
#   - days_late for a book returned after its due date
#   - days_late for a book returned on or before its due date
#   - can_borrow with a negative number raises ValueError (use self.assertRaises)


class BorrowingTests(unittest.TestCase):

    def test_can_borrow_below_limit(self):
        self.assertTrue(loans.can_borrow(2))

    def test_cannot_borrow_at_limit(self):
        self.assertFalse(loans.can_borrow(3))

    def test_negative_loans_raise_value_error(self):
        with self.assertRaises(ValueError):
            loans.can_borrow(-1)


class LateReturnTests(unittest.TestCase):

    def test_late_return(self):
        self.assertEqual(
            loans.days_late(
                date(2026, 3, 16),
                date(2026, 3, 19)
            ),
            3
        )

    def test_on_time_return(self):
        self.assertEqual(
            loans.days_late(
                date(2026, 3, 16),
                date(2026, 3, 16)
            ),
            0
        )

if __name__ == "__main__":
    unittest.main(verbosity=2)
