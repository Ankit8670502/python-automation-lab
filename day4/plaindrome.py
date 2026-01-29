n=int(input("enter a number :"))
reverse=0
original=n
while n>0:
    digit=n%10
    reverse=(reverse*10) + digit
    n=n//10
if reverse==original:
    print("Palindrome")
else:
    print("Not Palindrome")