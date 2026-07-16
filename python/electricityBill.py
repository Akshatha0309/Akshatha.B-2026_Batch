'''
1. Electricity Bill Calculator

An electricity company charges as follows:

| Units Consumed  | Rate per Unit |
| --------------- | ------------: |
| First 100 units |         ₹2.50 |
| Next 100 units  |         ₹4.00 |
| Next 100 units  |         ₹6.00 |
| Above 300 units |         ₹8.00 |

Additional rules:

* If the total bill exceeds ₹1500, apply a **10% discount**.
* If units consumed are **0 or negative**, print **"Invalid Input"**.
* If the final bill is less than ₹100, charge a **minimum bill of ₹100**.

**Example**

```
Input:
350

Output:
Total Bill = ₹1557.00
Discount Applied = ₹173.00
Final Bill = ₹1384.00
```

**Concepts Tested:**

* Nested if-else
* Range checking
* Arithmetic calculations

'''

units = float(input('Enter the number of units consumed: '))

if(units <= 0):
    print('Invalid input.')

else:

    if(units <= 100):
        total_price = units * 2.50

    elif(units <= 200):
        total_price =  (100 * 2.50) + ((units - 100) * 4.00)

    elif(units <= 300):
        total_price = (100 * 2.50) + ( 100 * 4.00) + ((units - 200) * 6.00)

    else:
        total_price = (100 * 2.50) + (100 * 4.00) + (100 * 6.00) + ((units - 300) * 8.00)
        
        print("Total Bill = ₹", total_price)

    if(total_price > 1500):
        discount = total_price * 10 / 100
    else:
        discount = 0

    final_bill = total_price - discount

    if(final_bill < 100):
        final_bill = 100

    print("Discount Applied = ₹", discount)
    print("Final Bill = ₹", final_bill)