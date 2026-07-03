# Assignment 1: Little Endian and Big Endian

## Objective

Understand the concepts of **Little Endian** and **Big Endian** memory storage.

---

# What is Endianness?

**Endianness** is the order in which bytes of a multi-byte data type are stored in computer memory.

Consider the hexadecimal number:

```text
0x12345678
```

It consists of four bytes:

```text
12   34   56   78
MSB              LSB
```

* **MSB** = Most Significant Byte
* **LSB** = Least Significant Byte

---

# Little Endian

In **Little Endian**, the **Least Significant Byte (LSB)** is stored at the lowest memory address.

### Example

Number:

```text
0x12345678
```

Memory Representation:

| Memory Address | Stored Byte |
| -------------: | :---------: |
|           1000 |      78     |
|           1001 |      56     |
|           1002 |      34     |
|           1003 |      12     |

Representation:

```text
LSB ------------------> MSB

78   56   34   12
```

### Definition

> Little Endian stores data from the **Least Significant Byte (LSB)** to the **Most Significant Byte (MSB)**.

### Examples

* Intel Processors
* AMD Processors
* Most Windows PCs
* Most Linux PCs

---

# Big Endian

In **Big Endian**, the **Most Significant Byte (MSB)** is stored at the lowest memory address.

### Example

Number:

```text
0x12345678
```

Memory Representation:

| Memory Address | Stored Byte |
| -------------: | :---------: |
|           1000 |      12     |
|           1001 |      34     |
|           1002 |      56     |
|           1003 |      78     |

Representation:

```text
MSB ------------------> LSB

12   34   56   78
```

### Definition

> Big Endian stores data from the **Most Significant Byte (MSB)** to the **Least Significant Byte (LSB)**.

### Examples

* Network Protocols
* Some ARM Systems
* Some PowerPC Systems

---

# Difference Between Little Endian and Big Endian

| Little Endian                    | Big Endian                           |
| -------------------------------- | ------------------------------------ |
| Stores LSB first                 | Stores MSB first                     |
| Lowest memory contains LSB       | Lowest memory contains MSB           |
| Used by Intel and AMD processors | Used by some ARM and PowerPC systems |
| Example: `78 56 34 12`           | Example: `12 34 56 78`               |

---

# Conclusion

* **Little Endian:** LSB → MSB
* **Big Endian:** MSB → LSB
* Most modern computers use **Little Endian** architecture.


# Assignment 2: What is Word Size?

## Objective

Understand the concept of **Word Size**, **64-bit Operating Systems**, and the meaning of **x64**.

---

# What is a Word?

A **word** is the standard amount of data that a processor can process in a single operation.

The size of a word depends on the processor architecture.

Examples:

| Processor        | Word Size |
| ---------------- | --------- |
| 8-bit Processor  | 8 bits    |
| 16-bit Processor | 16 bits   |
| 32-bit Processor | 32 bits   |
| 64-bit Processor | 64 bits   |

---

# What is Word Size?

**Word Size** is the number of bits that a CPU can process at one time.

For example:

* A **32-bit processor** processes **32 bits** of data in one operation.
* A **64-bit processor** processes **64 bits** of data in one operation.

A larger word size generally allows the processor to handle larger numbers, access more memory, and perform computations more efficiently.

---

# What is a 64-bit Operating System?

A **64-bit Operating System** is designed to work with a **64-bit processor**.

### Advantages

* Processes 64 bits of data at a time.
* Supports more than 4 GB of RAM.
* Provides better performance for modern applications.
* Can run 64-bit applications efficiently.

Examples:

* Windows 11 64-bit
* Ubuntu 64-bit
* Fedora 64-bit

---

# What Does x64 Mean?

When downloading software, you may see options such as:

```text
Windows x64
```

or

```text
64-bit
```

The term **x64** refers to the **64-bit processor architecture**.

Software labeled **x64** is compiled to run on **64-bit operating systems** and **64-bit processors**.

Examples:

* Chrome x64
* Visual Studio Code x64
* Python x64
* Java JDK x64

---

# What Does x86 Mean?

**x86** refers to **32-bit architecture**.

Software labeled **x86** is intended for **32-bit operating systems**, although it can often run on 64-bit Windows through compatibility support.

---

# Difference Between x86 and x64

| x86                       | x64                                 |
| ------------------------- | ----------------------------------- |
| 32-bit architecture       | 64-bit architecture                 |
| Supports up to 4 GB RAM   | Supports much larger amounts of RAM |
| Smaller memory addressing | Larger memory addressing            |
| Older architecture        | Modern architecture                 |

---

# Conclusion

* A **word** is the amount of data processed by a CPU in one operation.
* **Word Size** is the number of bits the processor can process at a time.
* **64-bit (x64)** software is designed for 64-bit processors and operating systems.
* Most modern computers use **64-bit operating systems** and **x64 applications**.


# Assignment 3: Check Endianness in Java and Python

## Objective

Write a program to determine whether the system uses **Little Endian** or **Big Endian** byte order.

> **Note:** Most modern Intel and AMD computers use **Little Endian** architecture.

---

# Java Program

```java
import java.nio.ByteOrder;

public class EndianCheck {
    public static void main(String[] args) {

        if (ByteOrder.nativeOrder().equals(ByteOrder.LITTLE_ENDIAN)) {
            System.out.println("System is Little Endian.");
        } else {
            System.out.println("System is Big Endian.");
        }
    }
}
```

### Sample Output

```text
System is Little Endian.
```

### Explanation

* `ByteOrder.nativeOrder()` returns the byte order of the current system.
* If it is `ByteOrder.LITTLE_ENDIAN`, the program prints **System is Little Endian.**
* Otherwise, it prints **System is Big Endian.**

---

# Python Program

```python
import sys

if sys.byteorder == "little":
    print("System is Little Endian.")
else:
    print("System is Big Endian.")
```

### Sample Output

```text
System is Little Endian.
```

### Explanation

* The `sys` module provides system-related information.
* `sys.byteorder` returns:

  * `"little"` for Little Endian systems.
  * `"big"` for Big Endian systems.

---

# Java (Manual Method)

```java
public class EndianCheckManual {
    public static void main(String[] args) {

        int number = 1;

        byte firstByte = (byte) number;

        if (firstByte == 1) {
            System.out.println("System is Little Endian.");
        } else {
            System.out.println("System is Big Endian.");
        }
    }
}
```

---

# Python (Manual Method)

```python
number = 1

little = number.to_bytes(4, byteorder='little')
big = number.to_bytes(4, byteorder='big')

print("Little Endian Representation:", little)
print("Big Endian Representation:", big)

import sys

print("System Byte Order:", sys.byteorder)
```

### Sample Output

```text
Little Endian Representation: b'\x01\x00\x00\x00'
Big Endian Representation: b'\x00\x00\x00\x01'
System Byte Order: little
```

---

# Summary

| Language | Method Used               | Recommended  |
| -------- | ------------------------- | ------------ |
| Java     | `ByteOrder.nativeOrder()` | ✅ Yes        |
| Python   | `sys.byteorder`           | ✅ Yes        |
| Java     | Manual byte check         | For learning |
| Python   | `to_bytes()`              | For learning |

---

# Conclusion

These programs determine the system's byte order (endianness). On most modern computers, the output will be:

```text
System is Little Endian.
```
