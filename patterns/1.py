class solution:
    def star(self,n):                 # self : we have to mention it cause by defalut py send obj (s) as 1 arg ,so it will show takes 1 positional arg 2 were given
        for i in range(n):
            for j in range(n):
                print("*",end="")          # end helps to print in same line
            print()                        # print() helps to goes to new line

s=solution()
s.star(5)                

#TC = o(n^2)
#sc = o(1)