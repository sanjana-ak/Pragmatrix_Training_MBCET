# Given a string s and an integer k, return true if s can be transformed into a palindrome by removing at most k characters. Otherwise, return false.
# A palindrome is a string that reads the same forward and backward.

# Example 1:
# Input: s = "abcdeca", k = 2
# Output: true

# Example 2:
# Input: s = "abbababa", k = 1
# Output: true





class Solution(object):
    def isValidPalindrome(self, s, k):
        a = s
        b = s[::-1]

        n = len(s)

        dp = [[0] * (n + 1) for _ in range(n + 1)]

        for i in range(1, n + 1):
            for j in range(1, n + 1):
                if a[i - 1] == b[j - 1]:
                    dp[i][j] = 1 + dp[i - 1][j - 1]
                else:
                    dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
        lps = dp[n][n]
        deletions = n - lps
        return deletions <= k


s = "abcdeca"
k = 2
obj = Solution()
print(obj.isValidPalindrome(s, k))
