#twosum

# nput: nums = [2,7,11,15], target = 9
# Output: [0,1]

# Example 2:
# Input: nums = [3,2,4], target = 6
# Output: [1,2]

class Solution(object):
    def twoSum(self, nums, target):
        
        for i in range(len(nums)):
            for j in range(i+1,len(nums)):
                if nums[i]+nums[j]==target:
                    return [i,j]
        return[] 
    
num= [2,7,11,21]
tar= 13
object = Solution()
print(object.twoSum(num,tar)) 