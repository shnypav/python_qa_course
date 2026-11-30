import unittest

from qa_airf231_fixture.arithmetic import item_count


class ItemCountTest(unittest.TestCase):
    def test_item_count_multiplies_boxes_by_items_per_box(self):
        self.assertEqual(item_count(3, 4), 12)


if __name__ == "__main__":
    unittest.main()
