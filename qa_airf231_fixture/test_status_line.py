import unittest

from status_line import status_line


class StatusLineTest(unittest.TestCase):
    def test_status_line_returns_exact_teal_4817_marker(self):
        self.assertEqual(status_line(), "teal-4817")

    def test_status_line_returns_same_marker_on_repeated_calls(self):
        self.assertEqual(status_line(), status_line())


if __name__ == "__main__":
    unittest.main()
