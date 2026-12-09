#leet 217

class Solution(object):
    def containsDuplicate(self, nums):
        
        seen= {}
        
        for num in nums:
            if num in seen:
                return True
            
            seen[num]=1
            
        return False
    

num= [2,8,1,7,4]   
object = Solution()
print(object.containsDuplicate(num)) 





        