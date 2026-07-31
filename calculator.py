print("Simple Calculator")

first = float(input("Enter first number: "))
second = float(input("Enter second number: "))

print("Choose operation")
print("+  for Addition")
print("-  for Subtraction")
print("*  for Multiplication")
print("/  for Division")

op = input("Enter operation: ")

if op == "+":
    result = first + second
    print("Answer =", result)

elif op == "-":
    result = first - second
    print("Answer =", result)

elif op == "*":
    result = first * second
    print("Answer =", result)

elif op == "/":
    if second != 0:
        result = first / second
        print("Answer =", result)
    else:
        print("Division by zero is not allowed")

else:
    print("Invalid operation")
