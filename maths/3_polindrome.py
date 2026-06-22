def polin(n):
    revnum=0
    dup=n
    while n>0:
        lastdigit = n % 10
        revnum = revnum * 10 +lastdigit
        n = n//10
    return dup == revnum

n =121
if polin(n):
    print(f"{n} is polindrom") 
else:
    print(f"{n} is not polindrom")     

    



