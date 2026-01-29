num=int(input("enter a three digit no. : "))
a=num%10
b=int(num/10)%10
c=int(num/100)%10
print(f"{a*100+b*10+c}")