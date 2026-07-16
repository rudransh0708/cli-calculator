from calculator import Calculator, DivisionByZeroError, NegativeNumberError

calc = Calculator()
while True:
    user_input = input(f"Pls enter in format (operation) (numher 1) (number 2)").strip().lower()
    parts = user_input.split()

    operation - parts[0]
    a = float(parts[1])
    b = float(parts[2])
    if operation == "add":
        result = calc.add(a, b)
    elif operation == "subtract":
        result = calc.subtract(a, b)
    elif operation == "multiply":
        result = calc.multiply(a, b)
elif operation == "divide":
    result = calc.divide(a, b)
elif operation == "power":
    result = calc.power(a, b)
else:
    print("Error: unknown operation")
    continue   # skip to next loop iteration
try:
    result = calc.divide(10, 0)
    print(result)
except DivisionByZeroError:
    print("Error: cannot divide by zero")

try:
    result = calc.sqrt(-50)
    print(result)
except NegativeNumberError:
    print("Error: cannot square root negative integers")