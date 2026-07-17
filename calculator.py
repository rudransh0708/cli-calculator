class DivisionByZeroError(Exception):
    pass

class NegativeNumberError(Exception):
    pass

class Calculator:
    def __init__(self):
        self.history = []
    def add(self, a, b):
        ans = a + b
        self.history.append({"op": "add", "a": a, "b": b, "result": ans})
        return ans
    def subtract(self, a, b):
        ans = a - b
        self.history.append({"op": "subtract", "a": a, "b": b, "result": ans})
        return ans
    def multiply(self, a, b):
        ans = a * b
        self.history.append({"op": "multiply", "a": a, "b": b, "result": ans})
        return ans
    def divide(self, a, b):
        if b == 0:
            raise DivisionByZeroError("Division by zero is not allowed")
        else:
            ans = a / b
        self.history.append({"op": "divide", "a": a, "b": b, "result": ans})
        return ans
    def power(self, a, b):
        ans = a ** b
        self.history.append({"op": "power", "a": a, "b": b, "result": ans})
        return ans
    def show_history(self):
        for entry in self.history:
            print(f"{entry['op']} {entry['a']} {entry['b']} = {entry['result']}")
    