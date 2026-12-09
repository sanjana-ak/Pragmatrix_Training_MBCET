class Solution:
    def minSubArrayLen(self, target, nums):

        left = 0
        currentSum = 0
        minLength = len(nums) + 1

        for right in range(len(nums)):

            currentSum += nums[right]

            while currentSum >= target:

                minLength = min(minLength, right - left + 1)

                currentSum -= nums[left]
                left += 1

        if minLength == len(nums) + 1:
            return 0

        return minLength


nums = [2, 3, 1, 2, 4, 3]
target = 7

solution = Solution()
print(solution.minSubArrayLen(target, nums))