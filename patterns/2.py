class solution:
    def p2(self,n):
        for i in range(n):
            print("* " * (i+1))           # it is simple method but tc =(n^2) and n starts from 0 not 1 so at first iteration 0+1 means 1 star in 2nd line
                                          #   1+1= 2 2 stars 
s=solution()
s.p2(5)    


class sol:
    def p2_1(self,n):
        for i in range(n+1):
            for j in range(i):
                print('* ',end="")       # if we gave more space inside end the spaces between the stars in line also increase
            print()
s=sol()
s.p2_1(5)            
