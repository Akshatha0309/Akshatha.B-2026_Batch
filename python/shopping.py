'''
4. Online Shopping Discount System

A customer enters:

* Total purchase amount
* Membership type

  * Gold
  * Silver
  * None
* Coupon available? (Yes/No)

Apply discounts in this order:

### Membership

* Gold → 20%
* Silver → 10%
* None → 0%

### Coupon

* Yes → Additional 5%
* No → 0%

### Extra Offer

If the bill after discounts is above ₹5000:

* Free Shipping

Otherwise

* Shipping Charge ₹150

Print

* Original Amount
* Membership Discount
* Coupon Discount
* Shipping
* Final Payable Amount

'''

purchase_amount = float(input('Enter the total purchase amount: '))
membership_type = str(input('Enter the membership type(Gold/Silver/None):'))
coupon_available = str(input('Is the coupon is available(Yes/No):'))


if(membership_type == 'Gold'):
    membership_discount = purchase_amount * 0.20
    final_amount = purchase_amount - membership_discount
elif(membership_type == 'Silver'):
    membership_discount = purchase_amount * 0.10
    final_amount = purchase_amount - membership_discount
else:
    membership_discount = 0
    final_amount = purchase_amount

if(coupon_available == 'Yes'):
    coupon_discount = final_amount * 0.05
    final_amount = final_amount - coupon_discount
else:
    coupon_discount = 0


if(final_amount > 5000):
    shipping = 0
else:
    shipping = 150
    final_amount += shipping

print('Original amount: ', purchase_amount)
print('Membership discount: ',membership_discount)
print('Coupon discount: ',coupon_discount)
print('shipping: ',shipping)
print('Final payable amount: ', final_amount)

    