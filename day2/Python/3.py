nums=[1,2,3,4,5,6]
k=int(input("enter k:"))
k=k%len(nums)
# Right rotation
#rotated = nums[-k:] + nums[:-k]
# Left rotation
rotated = nums[k:] + nums[:k]
print(rotated)