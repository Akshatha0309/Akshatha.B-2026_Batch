'''
1. Take the input from the iuser as inter numbers
2. Then multiply the number with 1-20.
3. Display the result.

For command line interface/ To run in the terminal

import sys

input_number=int(sys.argv[1])
for i in range (1,21): 
    print(f"{input_number:2} *{i:02} = {input_number * i:03}")

'''

input_number = int(input('Enter the number to get the multiplication table: '))
for i in range (1,21): 
    #print(f"{input_number:2} *{i:2} = {input_number * i:3}")
    print('%2d * %02d = %03d'%(input_number,i,input_number*i))


