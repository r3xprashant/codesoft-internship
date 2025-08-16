num1=float(input("Enter first number: "))
num2=float(input("Enter second number: "))
print("What do you want to do?\n1.Addition\n2.Subtraction\n3.Multiplication\n4.Division")
choice=int(input("Enter your choice:"))
if choice==1:
    result=num1+num2
    print(f"{num1} + {num2} = ",result)
elif choice==2:
    result=num1-num2
    print(f"{num1} - {num2} = ",result)
elif choice==3:
    result=num1*num2
    print(f"{num1} X {num2} = ",result)
elif choice==4:
    result=num1/num2
    print(f"{num1} / {num2} = ",result)
