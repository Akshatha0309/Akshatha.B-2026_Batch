#Check if a year is Leap year

'''
2010,2011,2013,2014,2015 is not a leap year because it is not divisible by 4.

2012,2016,2020 is a leap year because it is divisible by 4 but and 400.

1900,2000,2100 is not a leap year if it is divisible by 4 and 100 but not by 400.

first take the year

the year should be divisible by 4 and 400 but not by 100

yes 
    print as leap year 
no 
    not a leap year

'''


year = int(input('Enter the year to check if it is leap year or not: '))

if (year <= 0 or year > 9999 ):
    print('Please enter the valid input')
elif(year % 4 == 0) or (year % 400 == 0 and year % 100 != 0):
    print('It is a leap year')
else:
    print('It is not a leap year')

