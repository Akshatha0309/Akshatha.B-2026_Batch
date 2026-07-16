'''
write a code to take name, price and quantity then submit.

1. Take the input as string for the product name.
2. Enter the price of the product in float.
3. The quantity shoul be more than 0
4. Price = item * quantity.
5. if all the conditions are true then go to submit

'''
product_name = str(input('Enter the name of the product: '))
product_price = float(input('Enter the product price: '))
product_quantity = int(input('Enter the number of items: '))
final_price = product_price * product_quantity
if(product_price <= 0 or product_quantity <= 0 ):
    print('Please enter the valid input')
else:
    print('The final amount is', final_price, 'submitted')
