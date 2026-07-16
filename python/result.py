#Accept the average score from the user and print the result as follows: 
# 0 to 49 Fail 
# 50 to 69 Second Class 
# 70 to 89 First Class 
# 90 to 100 Distiction
#This loop will change based on the data which we will create in the future.

average_score = float(input('Enter the average score: '))

if(average_score < 0 or average_score > 100):
    print('Please enter the valid score')
elif(average_score < 49):
    print('Fail')
elif(average_score < 69):
    print('Second class')
elif(average_score < 89):
    print('First class')
else:
    print('Distinction')
