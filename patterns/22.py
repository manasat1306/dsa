class Solution:
    # Function to print Pattern 2
    def ptr22(self, n):        
        for i in range(2*n-1):
            for j in range(2*n-1):
                top=i
                left=j
                bottom = (2 * n-2)-i
                right = (2*n-2)-j

                mindis = min(top,bottom,left,right)

                print(n-mindis,end=" ")

         
            print()   
s=Solution()
s.ptr22(4)           
