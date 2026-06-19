class Solution:
    # Function to print Pattern 2
    def pattern6(self, n):               
       for i in range(1,n+1):
            for j in range(n,i,-1):
               print(" ",end=" ")

            for j in range(2*i-1):
               print("*",end=" ")

            for j in range(n,i,-1):
               print(" ",end=" ")

            print()   
s=Solution()
s.pattern6(5)   