class solution:
    def ptr16(self,n):
        for i in range(n):

            ch = chr(65+i)
            
            for j in range(i+1):
                print(ch,end="")
            print()

s=solution()
s.ptr16(5)




