#Print Prime numbers in decreasing order between M and N (M < N)
'''
read m,n

check m is less than n

start with n check the prime numbers with -1 iterations
if n==0 then go to next number which is not 0



'''

m = int(input('Enter a start number: '))
n = int(input('Enter a end number: '))
for i in range(n,m-1,-1):
    if i <= 1:
        continue

    is_prime = True
    
    for j in range(2, int(i**0.5) + 1):
        if i % j == 0:
            is_prime = False
            break

    if is_prime:
        print(i,end=" ")

