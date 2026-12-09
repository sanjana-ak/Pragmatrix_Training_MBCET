def longestRenewalWindow(days,k):
    
    left= 0
    maxlen= 0
    
    for right in range(len(days)):
        
        if days[right]-days[left]>k:
            left+=1
            
        maxlen= max(maxlen,right-left+1)
    
    return maxlen



days= [1,3,5,7,9]
k=4

print(longestRenewalWindow(days,k))