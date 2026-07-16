'''Find if a Number is a Perfect Square

Example:

25 is a Perfect Square because the square of 5 is 25.

50 is not a Perfect Square because the square of 7 is 49, which is not equal to 50.

90 is not a Perfect Square because the square of 9 is 81, which is not equal to 90.

First, enter a positive number and let it be N.

Then find the square root of N.

Convert the square root to an integer:
root = floor(sqrt(N))

Next, calculate the square of the integer root:
root * root

Then check whether the calculated square is equal to N.

If yes:
    Print "Perfect Square"

Else:
    Print "Not a Perfect Square"
'''


import math

N = int(input('Enter a positive number to check if it is perfect square or not: '))

if N > 0:
    root = int(math.sqrt(N))
    root = math.floor(root)  # remove the precision after the decimal part
    if root * root == N:
        print('Perfect Square')
    else:
        print('Not a Perfect square')
else:
    print('Enter the valid input')