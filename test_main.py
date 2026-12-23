import unittest

from main import review


class TestReview(unittest.TestCase):
    def test_review_exact_line(self):
        self.assertEqual(
            review(),
            "Exceeds expectations in photosynthesis; needs improvement in attending meetings he was never invited to.",
        )


if __name__ == "__main__":
    unittest.main()
