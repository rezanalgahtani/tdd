#!/bin/bash
# Functional tests for src/plot_fire_gdp.py. Run from the top of the repo:
#     bash test/func/test_fire_gdp.sh

test -e ssshtest || wget -q https://raw.githubusercontent.com/ryanlayer/ssshtest/master/ssshtest
. ssshtest

CO2=test/data/co2_test.csv
GDP=test/data/gdp_test.csv

run test_plot_runs python src/plot_fire_gdp.py --co2_file $CO2 \
    --gdp_file $GDP --country Brazil --out fire_gdp.png
assert_exit_code 0
assert_equal fire_gdp.png $( ls fire_gdp.png )
rm -f fire_gdp.png

run test_no_data python src/plot_fire_gdp.py --co2_file $CO2 \
    --gdp_file $GDP --country "Holy See" --out no_data.png
assert_exit_code 1
assert_in_stdout "No matching fire and GDP data"

run test_missing_file python src/plot_fire_gdp.py --co2_file no_such_file.csv \
    --gdp_file $GDP --country Brazil --out missing.png
assert_exit_code 1
assert_in_stdout "Could not find"

run test_missing_arguments python src/plot_fire_gdp.py
assert_exit_code 2
