'''
5. University Admission Eligibility

A student enters marks in:

* Mathematics
* Physics
* Chemistry
* English

Admission rules:

1. Every subject must be **at least 40 marks**.
2. Average must be at least **65%**.
3. Mathematics must be at least **75**.
4. Physics + Chemistry average must be at least **70**.

If eligible:

Assign a scholarship.

| Average   |  Scholarship |
| --------- | -----------: |
| ≥90       |         100% |
| 85–89.99  |          75% |
| 80–84.99  |          50% |
| 65–79.99  |          25% |
| Otherwise | No Admission |

Print either:

```
Eligible
Scholarship = 50%
```

or

```
Not Eligible
Reason: Mathematics marks below required minimum.

'''

marks1 = int(input('Enter the marks in Mathematics: '))
marks2 = int(input('Enter the marks in Physics: '))
marks3 = int(input('Enter the marks in Chemistry: '))
marks4 = int(input('Enter the marks in English: '))

if(marks1, marks2, marks3, marks4 == 40):
    average = (marks1 + marks2 + marks3 + marks4) / 4
if(average != 65):
if(marks1 != 75):
    
    