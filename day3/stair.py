#leet70



# class Solution(object):
#     def climbStairs(self, n):
#         a = 1
#         b = 1

#         for i in range(n):
#             a, b = b, a + b

#         return a


# # Main program
# n = int(input("Enter number of stairs: "))

# obj = Solution()
# result = obj.climbStairs(n)

# print("Number of ways:", result)





def climb(n):
    
    if n==0 or n==1:
        return 1
    
    return climb(n-1)+climb(n-2)

print(climb(4))