# tdd: forest fires and GDP

Combines forest fire CO2 emissions with GDP for one country at a time,
matched by year, and plots them.

## Introduction
Do countries with a larger economy have more or fewer CO2 emissions from
forest fires? This project looks at forest fire emissions (the
`Forest fires` column of `Agrofood_co2_emission.csv`) against GDP
(`IMF_GDP.csv`) for four countries with large forest fire emissions:
Brazil, Australia, the United States of America, and Mozambique.
GDP is in millions of each country's own currency, so each country is
looked at on its own instead of pooling them.

## Results

| Brazil | Australia |
|---|---|
| ![Brazil](doc/brazil_fire_gdp.png) | ![Australia](doc/australia_fire_gdp.png) |

| United States of America | Mozambique |
|---|---|
| ![United States of America](doc/usa_fire_gdp.png) | ![Mozambique](doc/mozambique_fire_gdp.png) |

- **Brazil** (1996-2020, 25 years): no clear pattern. Forest fire
  emissions jump up and down from year to year at every level of GDP.
  The highest value was in 1998.
- **Australia** (1990-2020, 31 years): emissions are mostly lower as GDP
  grows, except for two very high points at the highest GDP, which
  are 2019 and 2020.
- **United States of America** (1990-2020, 31 years): emissions are
  mostly between about 1,000 and 4,000 with no clear trend. The
  highest value is in 2020, one of the two years with the highest GDP.
- **Mozambique** (1991-2020, 30 years): emissions rise with GDP at
  first and then level off around 20,000-25,000.

Overall, GDP alone does not explain forest fire emissions. The pattern
is different in each country, and single years with very large fires
(for example Australia in 2019-2020) stand out more than any trend.

Note: in the data, the first few years for some countries have the
same forest fire value repeated (for example the United States has
1999.5617 for every year from 1990 to 1995). These show up as flat
rows of points on the left side of the plots.

## Methods
1. Download the two data files into a `data` folder (they are not
   committed):

       mkdir -p data
       curl -L "https://docs.google.com/uc?export=download&id=1AsXP_OGs1O_TDeXiZjk3fYV1SrG4vwXF" -o data/Agrofood_co2_emission.csv
       curl -L "https://docs.google.com/uc?export=download&id=19YEPysdnK7VCXuAe9Og9pwYkNT5CbQzr" -o data/IMF_GDP.csv

2. Install the packages:

       pip install matplotlib pycodestyle

3. Make the plots:

       mkdir -p doc
       python src/plot_fire_gdp.py --country "Brazil" --out doc/brazil_fire_gdp.png
       python src/plot_fire_gdp.py --country "Australia" --out doc/australia_fire_gdp.png
       python src/plot_fire_gdp.py --country "United States of America" --out doc/usa_fire_gdp.png
       python src/plot_fire_gdp.py --country "Mozambique" --out doc/mozambique_fire_gdp.png

How it works (`src/fire_gdp.py`):
- `get_data()` reads a CSV file and returns its rows, optionally only the
  rows where one column matches a value, and optionally the header.
- `get_column_index()` returns the position of a column name in a
  header, or `None` if it is not there.
- `get_fire_gdp_year_data()` gets the country's CO2 rows and GDP row,
  finds each CO2 year in the GDP header, and returns
  `[year, forest_fires, gdp]` for every year where both values exist.
  Years with an empty value, or not in the GDP header, are skipped.

`src/plot_fire_gdp.py` makes a scatter plot of these values for one
country. It also takes `--co2_file` and `--gdp_file` if the data files
are somewhere else.

## Testing
The functions were written with test driven development. Tests use
small files in `test/data` with real rows copied from the two data
files (`gdp_two_years.csv` has only the 2004 and 2005 columns of the
GDP file).

    python test/unit/test_fire_gdp.py
    bash test/func/test_fire_gdp.sh
    pycodestyle src/*.py test/unit/*.py

GitHub Actions runs all three on every push and on pull requests to
`main`.

## AI use
Parts of this assignment were written with help from Claude (Anthropic), 2026.
