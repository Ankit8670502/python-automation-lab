n=int(input("Enter number : "))
# fac=1
# if n<0:
#     print("Enter posistive number")
# else:
#     for i in range(1,n+1):
#         fac=fac*i
#     print(fac)

# Using Recursion
def fact(n):
     if n<0:
         return 0
     if n==1 or n==0:
         return 1
     else:
         return n*fact(n-1)
print(fact(n))