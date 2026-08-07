import tracemalloc
from typing import NamedTuple


csv_path = 'C:\\Users\\13234\\Documents\\advanced_python\\python-mastery\\Data\\ctabus.csv'


# with open(csv_path,'r') as file:
#     header = file.readline()

class slot_rides:
    __slots__ = ['route', 'date', 'daytype', 'rides']
    def __init__(self, route, date, daytype, rides):
        self.route = route
        self.date = date
        self.daytype = daytype
        self.rides = rides


class rides(NamedTuple):
    route : int
    date : str
    daytype : str
    rides : int
