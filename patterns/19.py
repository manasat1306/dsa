class solution:
    def ptr19(self,n):
        space = 0
        for i in range(n):
            print("*" * (n-i) ,end="")
            print(" " * space ,end="")
            print("*"* (n-i),end="")
            space+=2
            print()    
     
        space =  2*n-2
        for i in range(1,n+1):
            print("*" * i,end="")
            print(" " * space,end="")
            print("*" * i,end="")
            space-=2 
            print()

s=solution()
s.ptr19(5)




