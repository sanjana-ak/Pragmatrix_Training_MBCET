class Solution:
    def longestSubstring(self, s):
        
        hashSet = set()
        left = 0
        maxLength = 0
        
        for right in range(len(s)):
            while s[right] in hashSet:
                hashSet.remove(s[left])
                left += 1
            hashSet.add(s[right])
            maxLength = max(maxLength, right - left + 1)
        return maxLength


s="abcabcbb"
solution = Solution()
result = solution.longestSubstring(s)
print("Length of the longest substring without repeating characters:", result)