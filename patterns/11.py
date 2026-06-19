class Solution:
    # Function to print Pattern 2
    def ptr11(self, n):               
       for i in range(n):
            if i % 2 == 0:
               start = 1
            else:
               start = 0
            for j in range(i+1):
               print(start, end="")
               start= 1-start
            print()         
          
s=Solution()
s.ptr11(5)   