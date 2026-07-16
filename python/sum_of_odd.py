'''
Find sum of Odd digits in a number

Read the number.
Initialize sum = 0.
Extract the last digit using % 10.
Check if the digit is odd (digit % 2 != 0).
If it is odd, add it to sum.
Remove the last digit using // 10.
Repeat until the number becomes 0.
Print the sum.

'''
input_number = int(input('Enter the number: '))
sum = 0
while input_number > 0:
    digit = input_number % 10
    if(digit % 2 != 0):
        sum += digit
        
    input_number = input_number // 10
print(sum)
