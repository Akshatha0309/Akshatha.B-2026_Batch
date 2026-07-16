'''3. Triangle Analyzer

Read three sides of a triangle.

Determine:

1. Is it a valid triangle?
2. If valid, identify whether it is:

   * Equilateral
   * Isosceles
   * Scalene
3. Also determine whether it is:

   * Right-angled
   * Acute-angled
   * Obtuse-angled

If not valid, print:

```
Invalid Triangle
```

**Example**

```
Input
3
4
5

Output
Valid Triangle
Scalene
Right Angled
```

**Hint:** Compare the square of the longest side with the sum of the squares of the other two sides.
'''

side1 = int(input ('Enter the first side ogf the triangle: '))
side2 = int(input ('Enter the second side ogf the triangle: '))
side3 = int(input ('Enter the third side ogf the triangle: '))

if(side1 + side2 > side3 and side1 + side3 > side2 and side2 + side3 > side1 ):
    print('valid triangle')

    if(side1 == side2 == side3):
        print('Equilateral triangle')
    elif(side1 == side2 or side1 == side3  or side2 == side3 ):
        print('Isosceles triangle ')
    else:
        print('Scalene triangle')
    
    largest = max(side1,side2, side3)

    if(largest == side1):
        a,b,c = side1, side2, side3
    elif(largest == side2):
        a,b,c = side2, side1, side3
    else:
        a,b,c = side3, side1, side2

    if(a*a == b*b + c*c):
        print('Right-angled')
    elif(a*a < b*b + c*c):
        print('Acute-angled')
    else:
        print('Obtuse angle')
else:
    print('Invalid triangle')




