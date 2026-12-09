class Solution(object):
    def nextGreaterElement(self, nums1, nums2):
        
        stack = []
        dic = {}

        for num in nums2:
            while stack and stack[-1] < num:
                dic[stack.pop()] = num

            stack.append(num)

        for num in stack:
            dic[num] = -1

        return [dic[num] for num in nums1]


nums1 = [4, 1, 2]
nums2 = [1, 3, 4, 2]
obj = Solution()
print(obj.nextGreaterElement(nums1, nums2))