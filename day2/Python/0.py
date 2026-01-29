def analyse(nums):
    total=0
    max=float('-inf')
    min=float('inf')
    for i in range(0,len(nums)):
        total=total+nums[i]
        if nums[i]>max:
            max=nums[i]
        if nums[i]<min:
            min=nums[i]
        average=total/len(nums)
    return{
        "max:":max,
        "min:":min,
        "total:":total,
        "avg:":average
    }
nums=[1,4,6,7,3,5]
print(analyse(nums))