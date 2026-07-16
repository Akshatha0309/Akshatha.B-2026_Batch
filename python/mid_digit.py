'''
Find mid digit of the given number.

Read the number.
Count the total number of digits.
Find the middle position.
Remove digits from the right until the middle digit is at the end.
Print the last digit.

'''
input_number = int(input('Enter the number: '))
temp = input_number
count = 0
while temp > 0:
    count += 1
    temp = temp // 10

mid = count // 2

for i in range(mid):
    input_number = input_number // 10

print(input_number % 10)