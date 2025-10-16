try:
    num1 = int(input("enter num1: "))
    num2 = int(input("enter num2: "))
    result = num1/num2
    print(f"Result: {result}")
except ZeroDivisionError:
    print("Error: Cannot divide by zero.")
except ValueError:
    print("Error: Please enter valid integers.")
