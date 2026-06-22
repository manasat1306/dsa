def check_prime(n):
    if n<=1:
        return ("not prime")
    
    for i in range(2,int(n**0.5)+1):
        if n % i == 0:
            return (f"{n} not prime")

    return (f"{n} is prime")

print(check_prime(36))
print(check_prime(23))     




def check_prime(n):
    count = 0
    for i in range(1,int(n**0.5)+1):
        if n % i == 0:
            count += 1

            if n // i != i:    #no need to write these two 
                count +=1

    if count == 2:
        return ("prime")
    else:
        return ("not prime")            
    
print(check_prime(4))    
