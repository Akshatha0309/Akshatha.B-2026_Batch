'''
Print distinct Composite digits in a number
Composite digits: 4, 6, 8, 9
Prime digits: 2, 3, 5, 7
Neither prime nor composite: 0, 1

'''
input_number = int(input('Enter the number: '))
seen=[]
while input_number > 0:
    digit = input_number % 10
    if digit in (4,6,8,9) and digit not in seen:
        print(digit, end=' ')
        seen.append(digit)
    input_number = input_number // 10