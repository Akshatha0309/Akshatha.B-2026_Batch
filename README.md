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