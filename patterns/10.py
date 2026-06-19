class Solution:
    # Function to print Pattern 2
    def ptr10(self, n):               
       for i in range(1,2*n):
            stars = i
            if i>n:
                stars = 2*n-i

            for j in range(stars):
                print("*",end="")

            print()   
              
s=Solution()
s.ptr10(5)   