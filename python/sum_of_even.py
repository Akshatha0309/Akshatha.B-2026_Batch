input_number = int(input('Enter the number: '))
sum = 0
while input_number > 0:
    digit = input_number % 10
    if(digit % 2 == 0):
        sum += digit
        
    input_number = input_number // 10
print(sum)