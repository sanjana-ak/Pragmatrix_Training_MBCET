#leet: 258


# Given an integer num, repeatedly add all its digits until the result has only one digit, and return it.

 

# Example 1:
# Input: num = 38
# Output: 2
# Explanation: The process is
# 38 --> 3 + 8 --> 11
# 11 --> 1 + 1 --> 2 
# Since 2 has only one digit, return it.


class Solution:
    def adddig(self,n):
        
        while n>=10:
            total=0
            while n>0:
                lastDigit= n%10
                total+=lastDigit
                n//=10
            n=total
            
        return n
        
n= int(input("Enter a number: "))        

obj = Solution()
print(obj.adddig(n)) 