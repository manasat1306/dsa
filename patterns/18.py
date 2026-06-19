class solution:
    def ptr18(self,n):
        for i in range(n):
            for ch in range((ord("A")+n-1)-i, ord("A")+n):
                print(chr(ch),end="")
         
            print()

s=solution()
s.ptr18(5)




