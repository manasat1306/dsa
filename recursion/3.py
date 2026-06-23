def rec(start,n):
    if n > start:
        return
    print(start)
    rec(start-1,n)

rec(5,1)


#backtracking
def back(start,n):
    if start > n:
        return
    back(start+1,n)
    print(start)

back(1,5)
