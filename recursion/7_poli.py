def poli(i,a):
    if i >= len(a)//2:
        return True
    
    if a[i] != a[len(a)-i-1]:
        return False
    
    return poli(i+1,a)

a = "madam"
print(poli(0,a)) 
s = "madsm"
print(poli(0,s))   