# readport.py

import csv
from pprint import pprint
from collections import Counter
from exercise2_1 import read_rides_as_dicts

# A function that reads a file into a list of dicts
def read_portfolio(filename):
    portfolio = []
    with open(filename) as f:
        rows = csv.reader(f)
        headers = next(rows)
        for row in rows:
            record = {
                'name' : row[0],
                'shares' : int(row[1]),
                'price' : float(row[2])
            }
            portfolio.append(record)
    return portfolio

portfolio = read_portfolio('C:/Users/13234/Documents/advanced_python/python-mastery/Data/portfolio.csv')

rides_dict_list = read_rides_as_dicts()

rotas_counter = set()
number22bus_feb_2 = 0

for this_dict in rides_dict_list:
    rotas_counter.add(this_dict['route'])
    if this_dict['route'] == '22' and this_dict['date'] == '02/02/2011':
        number22bus_feb_2 += 1

print(number22bus_feb_2)

bus_routes_chicago = len(rotas_counter)

