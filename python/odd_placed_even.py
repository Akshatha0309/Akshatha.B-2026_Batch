'''
Find sum of Odd placed Even digits in a number

Read the number.
Start position = 1.
Extract each digit from the right using % 10.
If:
the position is odd, and
the digit is even,
then add the digit to the sum.
Remove the last digit using // 10.
Increment the position.
Repeat until the number becomes 0.

'''
input_number = int(input('Enter the number: '))
sum =0
position = 0
while input_number > 0:
    digit = input_number % 10
    if(digit % 2 != 0 and position % 2 == 0):
        sum += digit
    position += 1
    input_number = input_number  // 10
print(sum)