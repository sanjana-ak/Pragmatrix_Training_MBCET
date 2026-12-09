class Solution(object):
    def decodeways(self, str):
        
        if not str or str == '0':
            return 0

        n = len(str)
        dp = [0] * (n + 1)
        dp[0] = 1
        dp[1] = 1 if str[0] != '0' else 0

        for i in range(2, n + 1):
            onedigit = int(str[i-1:i])
            
            if 1 <= onedigit <= 9:
                dp[i] = dp[i] + dp[i-1]

            twodigit = int(str[i-2:i])
            
            if 10 <= twodigit <= 26:
                dp[i] = dp[i] + dp[i-2]

        return dp[n]


s = input("Enter string: ")
obj = Solution()
result = obj.decodeways(s)
print("Number of ways:", result)