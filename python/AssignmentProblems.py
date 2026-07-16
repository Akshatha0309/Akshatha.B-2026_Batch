#Program to accept name and salary. If salary > 3L and display if they have to pay tax.
'''
1. Take name as string, input from from user.

2. Take salary as double, input from user.

3. If salary > 3L:

Yes:
    print('You need to pay the Tax')
No:
    print('You do not need to pay the Tax')

'''

'''
employee_name=str(input('Enter the name of the employee: '))

employee_salary=float(input('Enter the salary of the employee: '))

if(employee_salary > 300000):
    print(f"{employee_name} has a salary of ${employee_salary}.")
    print('You need to pay the Tax')
else: 
    print(f"{employee_name} has a salary of ${employee_salary}.")
    print('You do not need to pay the Tax')

'''


'''
To find the largest of 3 numbers.

1. Take 3 numbers from the user it can be int or float.

2. Compare the numbers and find the largest number.

3.Display the largest number.

'''

'''
number1 = float(input('Enter the First number: '))

number2 = float(input('Enter the Second number: '))

number3 = float(input('Enter the Third number: '))

if(number1 >= number2 and number1 >= number3):
    print('The largest number is: ',number1)
elif(number2 >= number1 and number2 >= number3):
    print('The largest number is: ',number2)
else:
    print('The largest number is ', number3)

'''

'''
Student report card problem.

Write a program to accept student's name and score in 3 subjects. Display the total, average and class secured on the following citeria.
First class: Average score of 60 and above.
Second class: Average score of 50 and above.
Pass class: Average score of 35 and above.
Fail: Average score of less than 35.

1.take the input from the user for name and 3 subject marks.

2. check if the student has passed in the all 3 subjects:

Yes:
Calculate the total average and class secured.
Ten display it
No:
Display the message as fail.



'''

'''
student_name = str(input('Enter the name of the student: '))

Student_Subject1_marks = float(input('Enter the marks of the First Subject: '))

Student_Subject2_marks = float(input('Enter the marks of the Second Subject: '))

Student_Subject3_marks = float(input('Enter the marks of the Third Subject: '))

if (Student_Subject1_marks >= 35 and Student_Subject2_marks >= 35 and Student_Subject3_marks >= 35 ):
    
    total_marks = Student_Subject1_marks + Student_Subject2_marks + Student_Subject3_marks

    average_marks = total_marks / 3

    print('Total marks', total_marks)
    print('Average marks', average_marks)

    if(average_marks >= 60):
        print(f"{student_name} is in the first class with a score of {average_marks:.2f}.")
    elif(average_marks >= 50):
        print(f"{student_name} is in the second class with a score of {average_marks:.2f}." )
    else:
        print(f"{student_name} is in the pass class with a score of {average_marks:.2f}.")
else:
    print('The student has failed in the subject')

'''

'''



'''
