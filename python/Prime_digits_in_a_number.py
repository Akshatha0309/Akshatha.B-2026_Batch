#Print Prime digits in a number
'''
Read the number.
Extract each digit using % 10.
Check if the digit is 2, 3, 5, or 7.
If yes, print it.
Remove the last digit using // 10.
Repeat until the number becomes 0.

'''
input_number = int(input('Enter a number: '))
while input_number > 0:
    digit = input_number % 10
    if(digit ==2 or digit == 3 or digit == 5 or digit ==7):
        print(digit, end=' ')
    input_number=input_number//10
