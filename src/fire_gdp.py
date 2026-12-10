import csv


def get_data(file_name,
             query_column=None,
             query_value=None,
             return_header=False):
    """Return the rows of a CSV file, without the header.
    If query_column and query_value are given, return only the rows
    where the value in query_column equals query_value.
    If return_header is True, return (header, rows)."""
    rows = []
    with open(file_name, 'r') as f:
        reader = csv.reader(f)
        header = next(reader)
        for row in reader:
            if query_column is None or row[query_column] == query_value:
                rows.append(row)
    if return_header:
        return header, rows
    return rows


def get_column_index(header, column_name):
    """Return the position of column_name in header, or None if the
    name is not in the header."""
    try:
        return header.index(column_name)
    except ValueError:
        return None


def get_fire_gdp_year_data(co2_file, gdp_file, country):
    """Return a list of [year, forest_fires, gdp] for one country,
    matching the years in the CO2 file and the GDP file."""
    co2_header, co2_rows = get_data(co2_file, query_column=0,
                                    query_value=country,
                                    return_header=True)
    gdp_header, gdp_rows = get_data(gdp_file, query_column=0,
                                    query_value=country,
                                    return_header=True)
    if len(gdp_rows) == 0:
        return []
    gdp_row = gdp_rows[0]
    fires_index = get_column_index(co2_header, 'Forest fires')

    data = []
    for row in co2_rows:
        year = row[1]
        year_index = get_column_index(gdp_header, year)
        if year_index is None:
            continue
        fires = row[fires_index]
        gdp = gdp_row[year_index]
        if fires == '' or gdp == '':
            continue
        data.append([int(year), float(fires), float(gdp)])
    return data
