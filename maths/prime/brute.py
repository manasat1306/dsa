def prime(n):
    count = 0
    for i in range(1,n+1):
        if n % i == 0:
            count+=1
            #if n // i != i:          #u can skip these two line 
            #    count+=1
    if count == 2:
        print("prime")
    else:
        print("not prime")                

prime(5)

#TC = o(n)