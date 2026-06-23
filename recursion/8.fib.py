#brute
def brute(n):
    if n == 0:
        print(0)
    elif n == 1:
        print("0 1")
    else:
        fib = [0] * (n + 1)
        fib[0] = 0
        fib[1] = 1

        for i in range(2,n+1):
            fib[i] = fib[i -1] + fib[i-2]

        print(" ".join(str(num) for num in fib))

brute(5)    


#better
def better(n):
    if n == 0:
        print(0)
    else:
        sec_last = 0
        last = 1

        print(f"{sec_last} {last}",end = " ")

        for i in range(2,n+1):
            cur = last + sec_last
            sec_last = last
            last = cur
            print(cur,end = " ")    
        print()

better(5)


#optimal
def fib(n):
    if n <= 1:
        return n
    
    last = fib(n-1)
    slast = fib(n-2)
    return last + slast

print(fib(5))


#full series
def fib(n,a = 0,b = 1):
    if n == 0:
        return 
    print(a,end=" ")

    fib(n-1,b,a+b)
fib(3)   