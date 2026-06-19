class solution:
    def ptr20(self,n):
            spaces = 2*n-2
            
            for i in range(1,2*n):
                stars = i 
                if i > n:
                    stars = 2*n-i

                print("*" * stars,end="")
                print(" " * spaces,end="")
                print("*" * stars,end="")

                if i<n:
                    spaces -= 2
                else:
                    spaces +=2        
                                 
                print()

s=solution()
s.ptr20(5)




