import re


def getNumbers(str):
	array = re.findall(r'[0-9]+', str)
	
	return array


#drive the code

str = '12-20-2000'
array = getNumbers(str);

print(len(array))

print(*array)
