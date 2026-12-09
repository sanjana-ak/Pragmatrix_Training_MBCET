
class Solution(object):
    def maxUncrossedLines(self, nums1, nums2):
        m = len(nums1)
        n = len(nums2)

        dp = [[0] * (n + 1) for _ in range(m + 1)]

        for i in range(1, m + 1):
            for j in range(1, n + 1):

                if nums1[i - 1] == nums2[j - 1]:
                    dp[i][j] = 1 + dp[i - 1][j - 1]

                else:
                    dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

        return dp[m][n]


nums1 = [1, 4, 2]
nums2 = [1, 2, 4]
obj = Solution()
print(obj.maxUncrossedLines(nums1, nums2))
