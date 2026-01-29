num1=float(input("enter 1st number"))
operator=input("+,-,*,/")
num2=float(input("enter 2nd number"))
if operator=="+":
    print(f"{num1+num2}")
elif operator =="-":
    print(f"{num1-num2}")
elif operator=="*":
    print(f"{num1*num2}")
elif operator=="*":
    if num2==0:
        print(f"error")
    else:
        print(f"{num1/num2}")
else:
    print("invalid operator")
