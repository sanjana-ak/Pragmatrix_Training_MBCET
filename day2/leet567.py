
class Solution:
    def checkInclusion(self, s1, s2):

        left = 0
        s1Count = {}
        windowCount = {}

        for ch in s1:
            s1Count[ch] = s1Count.get(ch, 0) + 1

        for right in range(len(s2)):

            ch = s2[right]
            windowCount[ch] = windowCount.get(ch, 0) + 1

            if right - left + 1 > len(s1):
                leftChar = s2[left]
                windowCount[leftChar] -= 1

                if windowCount[leftChar] == 0:
                    del windowCount[leftChar]

                left += 1

            if windowCount == s1Count:
                return True

        return False


s1 = "ab"
s2 = "eidbaooo"

solution = Solution()
print(solution.checkInclusion(s1, s2))
