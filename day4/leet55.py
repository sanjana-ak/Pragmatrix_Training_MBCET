class Solution(object):
    def canJump(self, nums):
        maxReach=0
        for i in range(len(nums)):
            if i>maxReach:
                return False
            maxReach=max(maxReach,i+nums[i])
            if maxReach>len(nums)-1:
                return True
        return True
s=Solution()
nums = [3,2,1,0,4]
print(s.canJump(nums))