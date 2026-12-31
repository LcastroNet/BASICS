import re

# Date  Year Month Day
date = ['2000-01-03', 
    '2000-01-04',
    '2000-01-05',
    '2000-01-06',
    '2000-01-07',
    '2000-01-10',
    '2000-01-11',
    '2000-01-12',
    '2000-01-13',
    '2000-01-14',
    '2000-01-18',
    '2000-01-19'
    ]

def dateCleanUp(list):
    #Lenght of list
    
    #Declaration of list 
    year = []
    month = []
    day = []
    for x in range(len(list)):

        #Write date list value to variable (TEXT)
        text = date[x]

        #Find symbol in the variable
        array = re.findall(r'[0-9]+', text);
        # append value to each list
        year.append(array[0])

        month.append(array[1])
        
        day.append(array[2])
        
        print(year)

dateCleanUp(date);