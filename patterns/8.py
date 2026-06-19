class Solution:
    # Function to print Pattern 2
    def ptr8(self, n):               
       for i in range(n):
            for j in range(i):
               print(" ",end=" ")
            
            for j in range(2*n-(2*i+1)):
               print("*",end=" ")      

            for j in range(i):
               print(" ",end=" ")
               
            print()   
s=Solution()
s.ptr8(5)   