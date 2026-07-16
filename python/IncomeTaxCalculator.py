'''
Income Tax Calculator

Calculate income tax using the following slabs:

| Annual Income         |    Tax |
| --------------------- | -----: |
| Up to ₹3,00,000       | No Tax |
| ₹3,00,001–₹7,00,000   |     5% |
| ₹7,00,001–₹10,00,000  |    10% |
| ₹10,00,001–₹15,00,000 |    20% |
| Above ₹15,00,000      |    30% |

Additional rules:

* Senior citizens (age ≥ 60) get **₹50,000 extra exemption**.
* If tax exceeds ₹2,00,000, add **4% cess**.
* Invalid if age < 18.

**Input**

Income
Age


Print the final tax amount.
'''

income = float(input('Enter the annual income of the person:'))
age = int(input('Enter the age of the person: '))

if(age < 18):
     print('Invalid age.')
     exit()
elif(age >= 60):
    income = income - 50000

if(income <= 300000):
    tax_deduct = 0
else:
    if(income <= 700000):
        tax_deduct = income * (5/100)
    elif(income <= 1000000):
        tax_deduct = income * (10/100)
    elif(income <= 1500000):
        tax_deduct = income * (20/100)
    elif(income > 1500000):
        tax_deduct = income * (30/100)

if(tax_deduct > 200000):
     tax_deduct = tax_deduct + (tax_deduct * (4/100))

print('The final tax amount is: ', tax_deduct)




