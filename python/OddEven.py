#Check whether the number is odd or even

'''
-7,-5,-3,-1,1,3,5,7 are odd numbers which is not divisuble by 2.

-8,-6,-4,-2,0,2,4,6,8 are even numbers which is divisible by 2.

Let us take the number as input_number from the user.

if input_number is divisible by 2
yes:
 it is even number
no:
 it is odd number.

'''

input_number = int(input('Enter a number to check if it is odd or even: '))

if(input_number % 2 == 0):
    print('It is an even number')
else:
    print('It is a odd number')
