nums=list(map(int,input("Enter list element:").split()))
print(nums)
new =[]
for i in range(len(nums)-1,-1,-1):
    new.append(nums[i])
print(new)
print(nums[::-1])
nums.reverse()
print(nums)