#parameterised recursion
#sum of n natural numbers
def par(n,sum):
    
    if n < 1:
        print(sum)
        return
    par(n-1,sum+n)    

par(5,0)    


#fumctional recursion
def fun(n):
    
    if n == 0:
        return 0  
    return n + fun(n-1)
    
print(fun(5)) 