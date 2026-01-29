nums=list(map(int,input("enter list element:").split()))
# unique_list=set(nums)
# print(unique_list)

new =[]
for i in range(0,len(nums)):
    if(nums[i] in new):
        continue
    else:
        new.append(nums[i])
print(new)