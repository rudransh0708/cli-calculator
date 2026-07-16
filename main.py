from calculator import Calculator, DivisionByZeroError, NegativeNumberError

calc = Calculator()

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