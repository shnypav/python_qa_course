import pathlib
import unittest

BLUE_STATUS_PATH = pathlib.Path(__file__).with_name("blue_status.txt")


class BlueStatusFileTest(unittest.TestCase):
    def test_blue_status_file_contains_exact_readiness_string_with_one_trailing_newline(self):
        self.assertEqual(BLUE_STATUS_PATH.read_bytes(), b"ready-blue-4512\n")


if __name__ == "__main__":
    unittest.main()
