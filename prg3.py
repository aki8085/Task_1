print("       BASIC CALCULATOR     ")
try:
    num1 = float(input("Enter First Number  : "))
    num2 = float(input("Enter Second Number : "))

    addition       = num1 + num2
    subtraction    = num1 - num2
    multiplication = num1 * num2

    print("\n" + "-" * 45)
    fmt = lambda n: int(n) if n == int(n) else n
    print(f"Addition       : {fmt(addition)}")
    print(f"Subtraction    : {fmt(subtraction)}")
    print(f"Multiplication : {fmt(multiplication)}")

    if num2 == 0:
        print("Division       : Error — cannot divide by zero")
    else:
        division = num1 / num2
        print(f"Division       : {fmt(division)}")

    print("=" * 45)
except ValueError:
    print("⚠  Invalid input. Please enter numeric values only.")