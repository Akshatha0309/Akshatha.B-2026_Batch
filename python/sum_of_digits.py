'''
Take the input from the user which of any length let say sum_of_digit.

first initialize the sum to 0

then sum += sum_of_digit  % 10 gives the last digit or the reminder of the number
 then sum_of_digit //= 10

last print the value

'''

sum_of_digits = int(input('Enter the numbers: '))
sum = 0
while sum_of_digits > 0:

    sum += sum_of_digits % 10
    sum_of_digits //= 10
print(sum)




