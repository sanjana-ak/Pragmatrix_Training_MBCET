#leet:412




# Given an integer n, return a string array answer (1-indexed) where:

# answer[i] == "FizzBuzz" if i is divisible by 3 and 5.
# answer[i] == "Fizz" if i is divisible by 3.
# answer[i] == "Buzz" if i is divisible by 5.
# answer[i] == i (as a string) if none of the above conditions are true.
 

# Example 1:
# Input: n = 3
# Output: ["1","2","Fizz"]

# Example 2:
# Input: n = 5
# Output: ["1","2","Fizz","4","Buzz"]


class Solution(object):
    def fizzBuzz(self, n):
        
        arr=[]
        
        for i in range (1,n+1):
            if i%3==0 and i%5==0:
                arr.append("FizzBuzz")
                
            elif i%3 ==0:
                arr.append("Fizz")
                
            elif i%5 ==0:
                arr.append("Buzz")
                
            else:
                arr.append(str(i))
                
        return arr
 
n= int(input("Enter a number: "))   
s=Solution()
print(s.fizzBuzz(n))             