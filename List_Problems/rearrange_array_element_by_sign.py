## BRUTE FORCE
# nums = [3,1,-2,-5,2,-4]
# pos = []
# neg = []

# for i in range(0,len(nums)):
#     if nums[i] > 0:
#         pos.append(nums[i])
#     else:
#         neg.append(nums[i])

# for i in range(0,len(pos)):
#     nums[2 * i] = pos[i]
#     nums[(2*i)+1] = neg[i]
# print(nums)

## OPTIMAL 
nums = [5,10,-3,-1,-10,6]
result = [0] * len(nums)
pos = 0
neg = pos + 1
n = len(nums)

for i in range(0,n):
    if nums[i] >= 0:
        result[pos] = nums[i]
        pos += 2
    else:
        result[neg] = nums[i]
        neg += 2
print(result)