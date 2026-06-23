def rec(start,n):
    if start > n:
        return
    print(start)
    rec(start+1,n)

rec(1,5)



#backtracking
def backtrack(n):
    if n < 1:
        return
    backtrack(n-1)
    print(n)

backtrack(5)
