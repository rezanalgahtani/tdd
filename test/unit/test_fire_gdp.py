import os
import sys
import unittest

sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..', 'src'))
import fire_gdp  # noqa: E402


DATA_DIR = os.path.join(os.path.dirname(__file__), '..', 'data')
CO2_FILE = os.path.join(DATA_DIR, 'co2_test.csv')
GDP_FILE = os.path.join(DATA_DIR, 'gdp_test.csv')
# Only the 2004 and 2005 columns of the real GDP file
GDP_TWO_YEARS_FILE = os.path.join(DATA_DIR, 'gdp_two_years.csv')


class TestGetData(unittest.TestCase):

    def test_all_rows(self):
        rows = fire_gdp.get_data(CO2_FILE)
        self.assertEqual(len(rows), 7)
        self.assertEqual(rows[0][0], 'Brazil')
        self.assertEqual(rows[0][1], '1990')

    def test_query(self):
        rows = fire_gdp.get_data(CO2_FILE, query_column=0,
                                 query_value="Brazil")
        self.assertEqual(len(rows), 4)
        for row in rows:
            self.assertEqual(row[0], "Brazil")

    def test_query_no_match(self):
        rows = fire_gdp.get_data(CO2_FILE, query_column=0,
                                 query_value="Not A Country")
        self.assertEqual(rows, [])

    def test_query_name_with_comma(self):
        rows = fire_gdp.get_data(CO2_FILE, query_column=0,
                                 query_value="China, Hong Kong SAR")
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0][1], "1990")

    def test_return_header(self):
        header, rows = fire_gdp.get_data(GDP_FILE, query_column=0,
                                         query_value="Brazil",
                                         return_header=True)
        self.assertEqual(header[0], "Country")
        self.assertEqual(header[56], "2005")
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0][56], "2170584.50")


class TestGetColumnIndex(unittest.TestCase):

    def test_name_present(self):
        header = ['Area', 'Year', 'Forest fires']
        self.assertEqual(fire_gdp.get_column_index(header, 'Year'), 1)

    def test_name_absent(self):
        header = ['Area', 'Year', 'Forest fires']
        self.assertIsNone(fire_gdp.get_column_index(header, 'GDP'))

    def test_empty_header(self):
        self.assertIsNone(fire_gdp.get_column_index([], 'Year'))


class TestGetFireGdpYearData(unittest.TestCase):

    def test_brazil_2005(self):
        data = fire_gdp.get_fire_gdp_year_data(CO2_FILE, GDP_FILE, "Brazil")
        self.assertIn([2005, 18253.5232, 2170584.50], data)

    def test_skip_empty_gdp(self):
        # Brazil has no GDP value for 1990, so 1990 is skipped
        data = fire_gdp.get_fire_gdp_year_data(CO2_FILE, GDP_FILE, "Brazil")
        self.assertEqual(data, [[2004, 14437.5351, 1957751.20],
                                [2005, 18253.5232, 2170584.50],
                                [2006, 8342.4547, 2409449.90]])

    def test_skip_empty_fires(self):
        # San Marino has no forest fire value for 2007
        data = fire_gdp.get_fire_gdp_year_data(CO2_FILE, GDP_FILE,
                                               "San Marino")
        self.assertEqual(data, [])

    def test_skip_year_not_in_gdp_header(self):
        data = fire_gdp.get_fire_gdp_year_data(CO2_FILE, GDP_TWO_YEARS_FILE,
                                               "Brazil")
        self.assertEqual(data, [[2004, 14437.5351, 1957751.20],
                                [2005, 18253.5232, 2170584.50]])

    def test_country_not_in_gdp_file(self):
        # Holy See is in the CO2 file but not in the GDP file
        data = fire_gdp.get_fire_gdp_year_data(CO2_FILE, GDP_FILE,
                                               "Holy See")
        self.assertEqual(data, [])


if __name__ == '__main__':
    unittest.main()
