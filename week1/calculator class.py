#calculator class
class Calculator:
    def add(self, a, b):
        return a + b
    def subtract(self, a, b):
        return a - b
    def multiply(self, a, b):
        return a * b
    def divide(self, a, b):
        try:
            return a / b
        except ZeroDivisionError:
            return "Error"
def main():
    calc = Calculator()   
    while True:
        print("\nOperations: + (Add), - (Subtract), * (Multiply), / (Divide), exit")
        op = input("Choose an operation: ").strip().lower()
        if op == "exit":
            print("exit")
            break
        if op not in ("+", "-", "*", "/"):
            print("Invalid operation")
            continue
        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
        except ValueError:
            print("Invalid input")
            continue
        if op == "+":
            print(f"Result: {calc.add(num1, num2)}")
        elif op == "-":
            print(f"Result: {calc.subtract(num1, num2)}")
        elif op == "*":
            print(f"Result: {calc.multiply(num1, num2)}")
        elif op == "/":
            print(f"Result: {calc.divide(num1, num2)}")

if __name__ == "__main__":
    main()