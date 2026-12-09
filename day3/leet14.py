class Solution(object):
    def longestCommonPrefix(self, strs):

        prefix = strs[0]

        for word in strs:
            while not word.startswith(prefix):
                prefix = prefix[:-1]

                if prefix == "":
                    return ""

        return prefix
    
    
strs = ["flower", "flow", "flight"]
obj = Solution()
print(obj.longestCommonPrefix(strs))