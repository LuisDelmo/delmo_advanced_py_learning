import tracemalloc
from typing import NamedTuple


csv_path = 'C://Users//13234//Documents//advanced_python//python-mastery//Data//ctabus.csv'


# with open(csv_path,'r') as file:
#     header = file.readline()

class slot_rides:
    __slots__ = ['route', 'date', 'daytype', 'rides']
    def __init__(self, route, date, daytype, rides):
        self.route = route
        self.date = date
        self.daytype = daytype
        self.rides = rides


def read_rides_as_dicts():
    with open('C:/Users/13234/Documents/advanced_python/python-mastery/Data/ctabus.csv','r') as thisrides:
        headers = next(thisrides)
        
        lines = thisrides.readlines()

        rides = []
        for line in lines:
            line = line.replace('\n', '').split(',')
            rides.append({'route' : line[0],
                            'date': line[1],
                            'daytype': line[2],
                            'rides' : line[3]
            })

        return rides
            

