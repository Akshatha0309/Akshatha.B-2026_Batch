'''
Find smallest and biggest digit in a number

take the number from the user let n








'''

n = int(input('enter the number: '))
smallest = 9
largest = 0
while n > 0:
    digit = n % 10
    if digit < smallest:
        smallest = digit
    if digit > largest:
        largest = digit
    n //= 10
print('smallest: ', smallest)
print('Largest: ', largest)