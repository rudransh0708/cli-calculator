from calculator import Calculator, DivisionByZeroError, NegativeNumberError

def main():
    calc = Calculator()
    while True:
        user_input = input(f"Pls enter in format (operation) (number 1) (number 2)").strip().lower()
        parts = user_input.split()
        if user_input in ("exit", "quit"):
            break
        if user_input == "history":
            calc.show_history()   
            continue
        if len(parts) != 3:
            print("Error: usage: <operation> <num1> <num2>  (e.g. add 5 3)")
            continue

        operation = parts[0]
        try:
            a = float(parts[1])
            b = float(parts[2])
        except ValueError:
            print("Error: please enter valid numbers")
            continue
        if operation == "add":
            result = calc.add(a, b)
        elif operation == "subtract":
            result = calc.subtract(a, b)
        elif operation == "multiply":
            result = calc.multiply(a, b)
        elif operation == "divide":
            try:
                result = calc.divide(a, b)
            except DivisionByZeroError:
                print("Error: cannot divide by zero")   
                continue
        elif operation == "power":
            result = calc.power(a, b)
        else:
            print("Error: unknown operation")
            continue   # skip to next loop iteration
        print(f"here is the result: {result}")

if __name__ == "__main__":
    main()