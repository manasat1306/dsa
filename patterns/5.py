class Solution:
    # Function to print Pattern 2
    def pattern5(self, n):        
       for i in range(n):
            for j in range(n,i,-1):                 #range(start,stop,step)
               print("*",end=" ")
            print()   
s=Solution()
s.pattern5(5)           



class Solution:
    # Function to print Pattern 2
    def pattern5_1(self, n):        
       for i in range(1,n+1):
            for j in range(n-i+1):
               print("*",end=" ")
            print()   
s=Solution()
s.pattern5_1(5)           
