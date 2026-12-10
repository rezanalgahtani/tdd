def get_data(file_name,
             query_column=None,
             query_value=None,
             return_header=False):
    pass


def get_column_index(header, column_name):
    """Return the position of column_name in header, or None if the
    name is not in the header."""
    try:
        return header.index(column_name)
    except ValueError:
        return None


def get_fire_gdp_year_data(co2_file, gdp_file, country):
    pass
