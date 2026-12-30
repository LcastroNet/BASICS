import re

# Date  Year Month Day
date = '2000-01-03'

def dateCleanUp(list):
    year = []
    month = []
    day = []
    array = re.findall(r'[0-9]+', list)
    year.append(array[0])
    month.append(array[1])
    day.append(array[2])
    print(year)

