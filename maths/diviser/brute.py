def divisor(n):
    res = []
    for i in range(1,n+1):
        if n % i == 0:
            res.append(i)
    return res
print(*divisor(36),sep=",")          # if we use * it helps to unpack and sep it helps to add sepeartor like ,
                                     # without tjis without it will print in list