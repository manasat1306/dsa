class Solution:
    # Function to print Pattern 2
    def pattern6(self, n):               
       for i in range(n):
            for j in range(n,i,-1):
               print(n-j+1,end=" ")
            print()   
s=Solution()
s.pattern6(5)   