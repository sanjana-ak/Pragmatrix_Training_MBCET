#Input: x = -121
#Output: false
#Explanation: -121 not equal to 121-

class Solution:
    def ispal(self,x):
        
        if x<0:
            return False
        
        temp=x
        rev=0
        
        while x>0:
            lastDigit= x%10
            rev= rev*10+lastDigit
            x=x//10
            
        if(temp==rev):
            return True
        else:
            return False
        
        
x= int(input("Enter a number: "))        

obj = Solution()
print(obj.ispal(x))        