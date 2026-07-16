'''
Lucky digit problem

Read the number.
Find the sum of all digits.
Count the number of digits.
Calculate the average:

'''
input_number = int(input('Enter the number: '))
temp = input_number
count = 0
sum_digit = 0
while temp > 0:
    digit = temp % 10
    sum_digit += digit
    count += 1
    temp = temp // 10
average = sum_digit / count
print(average)