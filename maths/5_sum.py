#brute
def sum(n):
    total = 0
    for i in range(1,n+1):
        total += i
    return total
print(sum(5))

#TC = O(n)


#optimal
def sum(n):
    return n * (n+1)//2
print(sum(5))

#TC = o(1)