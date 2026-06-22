def countdigi(n):
    count = 0
    while n>0:
        count+=1
        n = n // 10
    return count       
print(countdigi(7789))



import math 
def cdigi(n):
    count = (int)(math.log10(n) + 1)
    return count
print(cdigi(7789))    

