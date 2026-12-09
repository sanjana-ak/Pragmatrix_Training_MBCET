class Solution(object):
    def jump(self, nums):
        jumps = 0
        maxReach = 0
        end = 0

        for i in range(len(nums) - 1):
            maxReach = max(maxReach, i + nums[i])

            if i == end:
                jumps += 1
                end = maxReach

        return jumps


s = Solution()
nums = [2,3,1,1,4]
print(s.jump(nums))