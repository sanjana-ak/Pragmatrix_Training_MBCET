class Solution(object):
    def mySqrt(self, n):

        left = 0
        right = n

        while left <= right:
            mid = left + (right-left) // 2

            if mid * mid == n:
                return mid

            elif mid * mid < n:
                left = mid + 1

            else:
                right = mid - 1

        return right
 
 
n=8   
obj = Solution()
print(obj.mySqrt(n)) 