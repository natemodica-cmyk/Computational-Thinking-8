print("Welcome to the calculator!")
print("Choose an operation. Options: ")
print("Addition")
print("Subtraction")
print("Multiplication")
print("Division")
print("")
operation = input("")

print("Choose two numbers:")
num1 = int(input("First number: "))
num2 = int(input("Second number: "))

if operation == "addition":
    print(num1 + num2)

elif operation == "subtraction":
    print(num1 - num2)

elif operation == "multiplication":
    print(num1 * num2)

elif operation == "division":
    print(num1 / num2)