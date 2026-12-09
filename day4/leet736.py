class Solution(object):
    def minCostClimbingStairs(self, cost):

        n = len(cost)

        dp = [0] * (n + 1)

        dp[0] = 0
        dp[1] = 0

        for i in range(2, n + 1):
            dp[i] = min(dp[i-1] + cost[i-1],
                        dp[i-2] + cost[i-2])

        return dp[n]


cost = list(map(int, input("Enter cost values: ").split()))
obj = Solution()
result = obj.minCostClimbingStairs(cost)
print("Minimum cost:", result)