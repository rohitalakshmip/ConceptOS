try:
    num1=int(input("Enter the first number : "))
    num2=int(input("Enter the second number : "))

    print("Addition is : ",num1+num2)
    print("Subtraction is : ",num1-num2)
    print("Multiplication is : ",num1*num2)
    print("Division is : ",num1/num2)

except ValueError:
    print("Please enter a valid number!")

except ZeroDivisionError:
    print("Division by zero is not allowed!")

finally:
    print("Calculator execution completed")
    