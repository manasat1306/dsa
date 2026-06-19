class solution:
    def ptr15(self,n):
        for i in range(n):
            for j in range(n-i):
                print(chr(65+j),end="")
            print()

s=solution()
s.ptr15(5)




