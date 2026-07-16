input_number = int(input('Enter the number: '))
if(input_number <= 1):
    print('Not a aprime number: ')
else:
    is_prime = True
    for i in range(2,input_number):
        if input_number % i == 0:
            is_prime = False
            break
if is_prime:
    print("It is a prime number")
else:
    print("Not a prime number")