

num1=float(input("Enter the first number:"))
num2=float(input("Enter the second number"))

"""print("choose an operation to perform :")

print("Addition(+)")
print("Subtraction(-)")
print("Multiplication(*)")
print("Division(/)")"""

#selecting the Aritmethic operation to perform 
choice=input("select the operation to perform(+, -, *, /): ")

#performing calculation based on the Arithmetic choice
if choice == '+':
    result= num1+num2  #Addition
    print("The addition of two numbers is :",result )

elif choice == '-':
    result=num1-num2 #Subtraction
    print("The Subtraction of two number is : ",result)

elif choice == '*':
    result=num1*num2 #Multipliction
    print("The Multiplication of two number is: ",result)

elif choice =='/':
    result=num1/num2 # Division
    print("The Division of two number is :",result)
elif choice=='%':
    if num2 == 0:
        print("Error ! Modulo by Zero is not allowed :")

    else:
        result=num1 % num2
        print("The modulo is:",result)
else:
    print("Invalid selection ! plese select +,-,*,/ or %")




