class solution:
    def reverse(self,n):
        revnum = 0

        while n>0:
            lastdigit = n % 10
            revnum = revnum * 10 +lastdigit
            n = n//10
        return revnum 

s=solution()
print(s.reverse(12345))