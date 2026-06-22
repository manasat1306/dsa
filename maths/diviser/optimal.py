import math
class soltion:
    def divisor(self,n):
        res = []
        for i in range(1,int(math.sqrt(n))+1):
            if n % i == 0:
                res.append(i)

                if i != n // i:
                    res.append(n // i)

        return res

s = soltion()
n =36
result=s.divisor(36)
final_res =sorted(result)
print("divisor of",n,":", *final_res)               


import math
class soltion:
    def divisor(self,n):
        res = []
        i=1
        while i*i<=n:
            if n % i == 0:
                res.append(i)

                if i != n // i:
                    res.append(n // i)

        return res

s = soltion()
n =36
result=s.divisor(36)
final_res =sorted(result)
print("divisor of",n,":", *final_res)               



