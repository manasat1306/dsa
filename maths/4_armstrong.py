def arm(n):
    sum=0
    dup = n
    digit =len(str(n))
    while n>0:
        ld = n % 10
        sum += ld ** digit
        n = n//10
    
    return sum == dup

n =1634
if arm(n):
    print(f"{n} is armstrong") 
else:
    print(f"{n} is not armstrong")     

    



