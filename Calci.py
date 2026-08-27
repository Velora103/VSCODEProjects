operator =input("Enter an operator")
num1=float(input("Enter a number"))
num2=float(input("Enter another number"))

if operator=="+":
    print(round((num1+num2), 3))
elif operator=="-":
    print(round((num1-num2), 3))
elif operator=="*":
    print(round((num1*num2), 3))
else:
    print(round((num1/num2), 3))
