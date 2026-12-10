import os
import sys
import unittest

sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..', 'src'))
import fire_gdp  # noqa: E402


class TestGetColumnIndex(unittest.TestCase):

    def test_name_present(self):
        header = ['Area', 'Year', 'Forest fires']
        self.assertEqual(fire_gdp.get_column_index(header, 'Year'), 1)

    def test_name_absent(self):
        header = ['Area', 'Year', 'Forest fires']
        self.assertIsNone(fire_gdp.get_column_index(header, 'GDP'))

    def test_empty_header(self):
        self.assertIsNone(fire_gdp.get_column_index([], 'Year'))


if __name__ == '__main__':
    unittest.main()
