"""Make a scatter plot of forest fire emissions vs GDP for one country."""
import argparse
import sys

import matplotlib
import matplotlib.pyplot as plt

import fire_gdp

matplotlib.use('Agg')


def main():
    parser = argparse.ArgumentParser(
        description='Plot forest fire emissions vs GDP for one country.')
    parser.add_argument('--co2_file', type=str,
                        default='data/Agrofood_co2_emission.csv',
                        help='CO2 emission data file')
    parser.add_argument('--gdp_file', type=str,
                        default='data/IMF_GDP.csv',
                        help='IMF GDP data file')
    parser.add_argument('--country', type=str, required=True,
                        help='Country name, as written in both files')
    parser.add_argument('--out', type=str, required=True,
                        help='Name of the output image, e.g. brazil.png')
    args = parser.parse_args()

    try:
        data = fire_gdp.get_fire_gdp_year_data(args.co2_file,
                                               args.gdp_file,
                                               args.country)
    except FileNotFoundError as e:
        print('Could not find file: ' + e.filename)
        sys.exit(1)

    if len(data) == 0:
        print('No matching fire and GDP data for ' + args.country)
        sys.exit(1)

    gdp = [row[2] for row in data]
    fires = [row[1] for row in data]

    fig, ax = plt.subplots()
    ax.scatter(gdp, fires)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.set_xlabel('GDP (millions, local currency)')
    ax.set_ylabel('Forest fire CO2 emissions')
    ax.set_title(args.country)
    plt.savefig(args.out, bbox_inches='tight')


if __name__ == '__main__':
    main()
