# Python Task 01 — System Information & Basic Automation

**Internship:** Cyber Security Summer Internship  
**Task:** 01 — Python Fundamentals & Basic Automation  
**Name:** John Doe  
**College:** XYZ College | **Branch:** CSE  

---

## Folder Structure

```
Python_Task_01_YourName/
│
├── system_info.py              # Part B — Personal system info display
├── user_input.py               # Part C — User input & formatted output
├── calculator.py               # Part D — Basic arithmetic calculator
├── system_details.py           # Part E — Live OS/Python system details
│
├── screenshot_python_version.png   # python --version output
├── screenshot_system_info.png      # Part B output
├── screenshot_user_input.png       # Part C output
├── screenshot_calculator.png       # Part D output
├── screenshot_system_details.png   # Part E output
│
└── README.md                   # This file
```

---

## Part A — Environment Setup

### Installation
- **Python 3.x** — Downloaded from [python.org](https://www.python.org)
- **VS Code** — Downloaded from [code.visualstudio.com](https://code.visualstudio.com)

### Verification
```bash
python --version
# Output: Python 3.12.3
```

📸 See: `screenshot_python_version.png`

---

## Part B — system_info.py

### What it does
Displays personal and internship details along with the current date and time using Python's `datetime` module.

### Concepts used
| Concept | Usage |
| Variables | Storing name, college, branch, internship |
| `datetime` module | Getting current date and time |
| f-strings | Formatted output with `f"..."` |
| `print()` | Displaying output to terminal |

### How to run
```bash
python system_info.py
```

### Sample output
```
=============================================
         SYSTEM INFORMATION
=============================================
Name       : John Doe
College    : XYZ College
Branch     : CSE
Internship : Cyber Security Summer Internship
Date & Time: 2026-06-05 08:45:57
=============================================
```

📸 See: `screenshot_system_info.png`

---

## Part C — user_input.py

### What it does
Interactively asks the user for their name, age, and favourite technology, then prints a personalised formatted summary.

### Concepts used
| Concept | Usage |
|---|---|
| `input()` | Reading user input from keyboard |
| Variables | Storing name, age, technology |
| f-strings | Building dynamic greeting message |
| `print()` | Displaying formatted output |

### How to run
```bash
python user_input.py
```

### Sample output
```
=============================================
         USER PROFILE
=============================================
Enter your name            : Akii
Enter your age             : 22
Enter your favorite tech   : Data Analysist

=============================================
Hello AKii                  !
You are 22 years old.
Your favorite technology is Data Analysist.
=============================================
```

📸 See: `screenshot_user_input.png`

---

## Part D — calculator.py

### What it does
Takes two numbers from the user and performs all four basic arithmetic operations: addition, subtraction, multiplication, and division. Includes error handling for division by zero and non-numeric input.

### Concepts used
| Concept | Usage |
|---|---|
| `input()` | Reading two numbers from user |
| `float()` | Converting string input to numbers |
| Arithmetic operators | `+`, `-`, `*`, `/` |
| `if/else` | Handling division by zero |
| `try/except` | Catching invalid (non-numeric) input |
| f-strings | Displaying results |

### How to run
```bash
python calculator.py
```

### Sample output
```
=============================================
           BASIC CALCULATOR
=============================================
Enter First Number  : 10
Enter Second Number : 5
---------------------------------------------
Addition       : 15
Subtraction    : 5
Multiplication : 50
Division       : 2
=============================================
```

📸 See: `screenshot_calculator.png`

---

## Part E — system_details.py

### What it does
Uses Python's built-in standard library modules to automatically detect and display live system information — operating system, username, working directory, and Python version — without any manual input.

### Concepts used
| Concept | Usage |
|---|---|
| `os` module | `os.getcwd()` for current directory, `os.environ` for username |
| `platform` module | `platform.system()`, `platform.release()`, `platform.machine()` |
| `sys` module | `sys.version`, `sys.executable` for Python info |
| `import` statement | Importing standard library modules |
| f-strings | Displaying results |

### How to run
```bash
python system_details.py
```

### Sample output
```
==================================================
         DETAILED SYSTEM INFORMATION
==================================================
Operating System  : Windows 11
OS Version        : 10.0.26200
Machine Type      : AMD64
Current Username  : AKHIL VARGISE S
Working Directory : C:\Users\AKHIL VARGISE S\OneDrive\Desktop\PYTHON\Task 1
Python Version    : 3.14.0
Python Executable : C:\Users\AKHIL VARGISE S\AppData\Local\Python\pythoncore-3.14-64\python.exe
==================================================
```

📸 See: `screenshot_system_details.png`

---

## Key Python Concepts Practiced

| Concept | Where used |
|---|---|
| Variables & data types | All programs |
| `input()` and `print()` | Parts C, D |
| f-strings (formatted output) | All programs |
| Arithmetic operators `+ - * /` | Part D |
| `if / else` (conditional logic) | Part D |
| `try / except` (error handling) | Part D |
| Standard library modules | Parts B, E |
| `import` statements | Parts B, E |

---