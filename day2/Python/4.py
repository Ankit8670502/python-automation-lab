nums = [65,76,32,45,98,1]
max1=float('-inf')
max2=float('-inf')
for i in range(0,len(nums)):
    if nums[i]>max1:
        max2=max1
        max1=nums[i]
    elif max1>nums[i] and nums[i]>max2 and nums[i]!=max1:
        max2=nums[i]
    else:
        continue
print(max2)

# max1>nums[i] it already checked