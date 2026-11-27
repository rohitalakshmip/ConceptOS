try:
    num1 = int(input("Enter a number : "))
    num2 = int(input("Enter another number : "))
    print("Number is : ",num1/num2)
except ValueError:
    print ("Please enter a valid number!")
except ZeroDivisionError:
    print("Division by zero is not allowed!")
finally:
    print("Execution completed!")