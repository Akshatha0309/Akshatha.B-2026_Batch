# Akshatha.B-2026_Batch
For learning programming language and Java Full Stack

# MTD 2026 - Batch 1

This repository is created for the **1st Batch of 2026** at **MTD** for the course **Competitive Programming and Java Full Stack**.

---

# Notes

## Organizing Your System

We must organize all files and folders properly in our system.

### Step 1: Create a Software Folder

- Create a folder named **Software** in the **C:** drive.
- Inside the **Software** folder, create one folder for each software you wish to install.
- Download the software setup (`.exe`/`.msi`) file.
- Move (Cut & Paste) the downloaded installer from the **Downloads** folder into its respective folder inside the **Software** folder.
- Install the software by double-clicking the installer from this location.

---

## What Gets Installed?

Whenever we install software, the following components may be installed:

- Program code
- Libraries / Modules / Packages
- Compiler (if applicable)
- Runtime / Execution Environment (if applicable)

To use the software, we generally get one or both of the following types of applications:

1. CLI (Command Line Interface)
2. GUI (Graphical User Interface)

---

## Examples

### Python

When Python is installed, we get:

- CLI
  - `python`
  - `pip`
- GUI
  - **IDLE (Python Shell)**

### Node.js

When Node.js is installed, we get:

- CLI
  - `node`
  - `npm`

### MySQL

When MySQL is installed, we get:

- CLI
  - `mysql`
- GUI (Optional)
  - **MySQL Workbench**

---

## Environment Variables (PATH)

Some software installations do not make their CLI commands available globally.

In such cases:

1. Copy the installation path of the executable.
2. Add this path to **Environment Variables → PATH**.
3. Close and reopen the Command Prompt or Terminal.

> **Note:** The currently opened terminal will not recognize the changes until it is restarted.

---

# Required Software Installations

| Software | Purpose |
|----------|---------|
| Notepad++ | Quick note taking |
| Visual Studio Code (VS Code) | IDE / Code Editor |
| Eclipse IDE | Java Development |
| JDK (Java Development Kit) | Java Compiler, JVM, and Libraries |
| Python | Python Interpreter, Libraries, and IDLE Shell |
| Git | Run Git commands |
| GitHub Desktop | Perform Git operations using GUI |
| MySQL | Practice SQL / RDBMS |
| MongoDB | Practice NoSQL (Server & Compass) |
| Node.js | Practice JavaScript |

---

# Learning Folder

Choose one drive in your laptop (preferably **D:** or **E:** instead of **C:**) for learning purposes.

Create:

```text
Learning
```

If your laptop has only the **C:** drive:

```text
C:\Learning
```

---

# GitHub Setup

## Step 1: Create a GitHub Account

Create a GitHub account using:

- Permanent email address
- Permanent phone number

Login to your account.

---

## Step 2: Create a Repository

Repository name:

```text
mtd2026
```

---

## Step 3: Clone the Repository

Open the **Learning** folder.

Run:

```bash
git clone <repository-url>
```

Example:

```bash
git clone https://github.com/your-username/mtd2026.git
```

---

## Push and Pull

- **Push** → Upload local repository to GitHub.
- **Pull** → Download latest changes from GitHub.

Commands:

```bash
git pull
git pull origin main
```

---

## Git Add

```bash
git add <PATH>
```

Unstage files:

```bash
git restore --staged .
```

---

## Git Commit

```bash
git commit -m "MESSAGE"
```

---

## Git Push

```bash
git push origin main
git push
```

---

# Create GitHub Personal Access Token (PAT)

1. Click Profile.
2. Settings.
3. Developer Settings.
4. Personal Access Tokens.
5. Tokens (Classic).
6. Generate New Token.
7. Notes.
8. Expiry → No Expiry.
9. Select **repo**.
10. Generate Token.
11. Save the token safely.

---

# Day 2 (03-07-2026)

## Git Configuration

```bash
git config --global user.name "username"
git config --global user.email "email@example.com"
```

Clone using PAT:

```bash
git clone https://PAT@github.com/username/repository.git
```

---

# Assignment 1

## Unsigned Numbers

Example:

Decimal:

```text
125
```

Binary:

```text
1111101
```

Examples:

- 5 requires 3 bits.
- 20 requires 5 bits.
- 125 requires 7 bits.

Standard storage sizes:

- 4 bits → Nibble
- 8 bits → Byte
- 16 bits
- 32 bits
- 64 bits

---

# Assignment 2

## Number of Values

| Bits | Values |
|------|--------|
| 1 | 2 |
| 2 | 4 |
| n | 2ⁿ |

4 bits store:

```text
0 – 15
```

Signed 4-bit range:

```text
-8 to +7
```

---

# Negative Number Storage (Two's Complement)

Example:

```text
-21
```

Binary of 21:

```text
00010101
```

1's Complement:

```text
11101010
```

2's Complement:

```text
11101011
```

MSB = 1 indicates a negative number.

---

# Assignment 3

## Java Primitive Data Types

| Data Type | Size |
|-----------|------|
| byte | 1 byte |
| short | 2 bytes |
| int | 4 bytes |
| long | 8 bytes |
| float | 4 bytes |
| double | 8 bytes |
| boolean | 1 bit |
| char | 2 bytes |

Reference types store object references.

---

## Python Data Types

- int
- float
- bool
- str
- chr

All data types in Python are objects.

---

# Arithmetic Operators

Java:

```text
+  -  *  /  %
```

Python:

```text
+  -  *  /  %  **  //
```

Examples:

```text
5 - 6 + 3
```

Evaluates left to right.

```text
4 + 7 / 2
```

Division happens first.

```python
2 ** 3 ** 2
```

Output:

```text
512
```

In Java:

```java
Math.pow(2, Math.pow(3, 2));
```

# DAY 3 – 06-07-2026

## Arithmetic Operations in Java

### Example 1

```java
int num = 40 / 7;
System.out.println(num);
```

**Output**

```text
5
```

**Explanation**

- Both operands are integers.
- Integer division removes the fractional part.
- Therefore, `40 / 7 = 5`.

---

### Example 2

```java
float num = 40 / 7;
System.out.println(num);
```

**Output**

```text
5.0
```

**Explanation**

- `40 / 7` is performed as integer division first.
- Result is `5`.
- Then `5` is converted to `5.0` and stored in the float variable.

---

### Example 3

```java
float num = 40 / 7.0f;
System.out.println(num);
```

**Output**

```text
5.7142854
```

**Explanation**

- Since one operand is a floating-point number (`7.0f`), floating-point division is performed.
- The decimal value is preserved.

> **Note:** If written as `int num = 40 / 7.0;`, Java will produce a compilation error because a `double` result cannot be stored directly in an `int`.

---

## Assignment 4

Assignment 4 was given.

---

# Relational Operators

Relational operators compare two values and produce a Boolean result.

## Operators

```text
<
>
<=
>=
==
!=
```

### Properties

- Input: Numbers
- Output: Boolean (`true` or `false`)
- All relational operators are **binary operators**.

### Operator Precedence

Highest → Lowest

1. Arithmetic Operators
2. Relational Operators
3. Logical Operators
4. Assignment Operator

### Post Increment Example

```java
int num = 5;
int result = num++;
```

Execution:

1. `result = 5`
2. `num` becomes `6`

Final values:

```text
num = 6
result = 5
```

---

## Assignment 5

Assignment 5 was given.

---

## Assignment 6

Assignment 6 was given.

---

# Intervals

## Closed Interval

```
[10, 20]
```

Meaning:

- 10 and 20 are included.

Condition:

```java
i >= 10 && i <= 20
```

---

## Open Interval

```
(20, 40)
```

Meaning:

- 20 and 40 are excluded.

Condition:

```java
i > 20 && i < 40
```

---

## Left Open Interval

```
(15, 25]
```

Meaning:

- 15 excluded
- 25 included

Condition:

```java
i > 15 && i <= 25
```

---

## For Loop Examples

```java
for (int i = 1; i <= 10; i++)
```

Equivalent to

```java
for (int i = 1; i < 11; i++)
```

---

# Assignment 7

Assignment 7 was given.

---

# Logical Operators

## Operators

```text
&
|
!
&&
||
```

> **Python supports only short-circuit logical operators:**

```text
and
or
not
```

### Properties

- Input: Boolean values
- Output: Boolean value

---

## Example 1 (Short-Circuit OR)

```java
int a = 3, b = 5, c = 10;

if (a-- <= b || b++ != c)
    System.out.println("Mysuru");
else
    System.out.println("Hunasuru");

System.out.println(a + " " + b + " " + c);
```

---

## Example 2 (Bitwise OR)

```java
int a = 3, b = 5, c = 10;

if (a-- <= b | b++ != c)
    System.out.println("Mysuru");
else
    System.out.println("Hunasuru");

System.out.println(a + " " + b + " " + c);
```

---

## Increment Operator Example

```java
int x = 4, y = 5, z = 1;

x++;
System.out.println(x + " " + y + " " + z);

++x;
System.out.println(x + " " + y + " " + z);

y = z++;
System.out.println(x + " " + y + " " + z);

x = ++y;
System.out.println(x + " " + y + " " + z);

z = x++ + ++x;
System.out.println(x + " " + y + " " + z);
```

---

# Bitwise Operators

## Operators

```text
~
&
|
^
>>
<<
```

### Description

| Operator | Meaning |
|----------|---------|
| `~` | Bitwise NOT |
| `&` | Bitwise AND |
| `|` | Bitwise OR |
| `^` | Bitwise XOR |
| `>>` | Right Shift |
| `<<` | Left Shift |

---

## Pending Topic

- Problems on Bitwise Operators

---

# Expressions Discussed

Arithmetic Expression

```text
4 + 7 - 2 + 1
```

Assignment Expression

```text
x = y
```

Python Power Operator

```python
2 ** 3 ** 2
```

Object Access Example

```java
obj1.x_axis

Point p = new Point(3, 4);
```

# DAY 4 – Tuesday (07-07-2026)

## Primitive vs Object

### Primitive Variable

```java
int number = 10;
```

Here, the variable `number` is a **primitive variable**.

- It stores only the value `10`.
- It does not contain any additional information or methods.

---

### Primitive Array in C/C++

```c
int array[10];
```

In **C/C++**, an array is also considered **primitive**.

- It contains only 10 integer elements.
- No methods or additional information are associated with it.

---

### Array in Java

```java
int[] array = new int[10];
```

In **Java**, an array is an **object**.

- It stores integer elements.
- It also contains additional information such as its length.
- Since it is an object, it inherits features from Java's object model.

---

# High Cohesion (Single Responsibility Principle - SRP)

A solution should solve **only one problem at a time**.

> **Do one job at a time.**

Every class, function, or method should have only one responsibility.

---

# SOLID Principles

SOLID is a set of five object-oriented design principles that help build maintainable and scalable software.

- **S** – Single Responsibility Principle (SRP)
- **O** – Open/Closed Principle (OCP)
- **L** – Liskov Substitution Principle (LSP)
- **I** – Interface Segregation Principle (ISP)
- **D** – Dependency Inversion Principle (DIP)

---

# Naming Variables

## Generic Information

```java
int number;
```

The name is very general.

---

## Specific Information

```java
int age;
```

The variable represents an age.

---

## Specialized Information

```java
int student_age;
```

The variable clearly represents a student's age.

---

# Class Example

```java
class StudentAge {

    int age;
    int maxAge;
    int minAge;

}
```

Objects:

```java
StudentAge vtu_age;
```

```text
Minimum Age = 18
Maximum Age = 60
```

```java
StudentAge jntu_age;
```

```text
Minimum Age = 16
Maximum Age = 80
```

---

# Practice Problems

## Problem 1

Check whether a given year is a **Leap Year**.

---

## Problem 2

Check whether a given number is a **Perfect Square**.

---

## Problem 3

Accept the average score from the user and display the result.

| Marks | Result |
|--------|--------|
| 0 – 49 | Fail |
| 50 – 69 | Second Class |
| 70 – 89 | First Class |
| 90 – 100 | Distinction |

---

# Steps to Solve a Problem

## Step 1: Understand the Problem

- Read the problem carefully.
- Remove unnecessary information.
- Identify the **Input (I/P)**.
- Identify the **Output (O/P)**.
- Understand all important conditions.

---

## Step 2: Build the Solution

Develop the logic using:

- Trial and Error
- Formula
- Algorithm

> Avoid thinking about programming syntax at this stage.

---

## Step 3: Write the Algorithm

Write a step-by-step solution.

Each step should be:

- Finite
- Simple
- Unambiguous
- Follow the **Single Responsibility Principle (SRP)**

---

## Step 4: Write the Pseudocode (Fake Code)

Convert the algorithm into simple programming-like statements.

---

## Step 5: Write the Program

Implement the pseudocode in the desired programming language.

---

## Step 6: Validate and Optimize (Optional)

- Test the program.
- Verify the correctness.
- Check efficiency.
- Optimize the solution if possible.

---

# Assignment 8

Assignment 8 was given.

---

# Evolution of Programming Languages

## 1. Machine Language

- First generation language.
- Written in binary (0 and 1).
- Directly understood by the computer.
- Very difficult for humans.

---

## 2. Human-Friendly Language (Assembly Language)

- Uses mnemonics instead of binary.
- Easier than machine language.
- Requires an assembler.

---

## 3. Domain-Oriented Languages

Languages developed for specific domains.

Examples:

- COBOL
- FORTRAN

Initially, programming languages were mainly domain-specific.

---

## 4. Domain-Friendly Languages

Languages designed for general-purpose programming.

Examples:

- C
- Pascal

These languages made programming easier for developers.

---

## 5. Object-Oriented Programming Languages (OOPL)

Examples:

- Simula 67
- C++ (C with Classes)

These languages introduced concepts such as:

- Objects
- Classes
- Inheritance
- Polymorphism
- Encapsulation

---

# Evolution of C++

```
C
        +
Object-Oriented Concepts
        ↓
      C++
```

C++ extended the C language by introducing object-oriented programming concepts, mainly through inheritance.

---

# Relationship Between C and C++

Every **C program** is also a **C++ program**.

However,

**Every C++ program is NOT a C program.**

Reason:

- C++ is a **superset** of C.
- C is a **subset** of C++.

```
C ⊂ C++
```

---

# Limitations of C++

Some features of C++ made it less suitable as a strict object-oriented language.

Examples include:

- Friend functions
- Private inheritance
- Global variables
- Global functions
- Operator overloading
- Objects created in the stack area

Because of these issues, software experts wanted a **Strict Object-Oriented Programming Language**.

---

# Introduction of Java

Java was introduced to overcome many of the limitations of C++.

Java provides:

- Strict object-oriented programming (except primitive data types)
- Platform independence
- Automatic memory management
- Better security
- Simpler syntax

---

# Assignments

- Assignment 9 was given.
- Assignment 10 was given.
- Assignment 11 was given.