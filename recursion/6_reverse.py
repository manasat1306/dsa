#brute         TC = o(n)  Sc = o(n)
def reverse(arr):
    n = len(arr)
    new_ar = [0] * n
    for i in range(n):
        new_ar[i] = arr[n-1-i]
    return new_ar                           
print(reverse([1,2,3,4]))    

#better          TC = o(n)  sc = o(1)
def reverse(arr):
    a1 = 0
    a2 = len(arr) - 1

    while a1 < a2:
        arr[a1],arr[a2] = arr[a2],arr[a1]
        a1+=1
        a2-=1
    return arr
arr = [1,2,3,4]
print(reverse(arr))
#print(arr)
#print(" ".join(map(str,arr)))      #no need this  


#built in fun      TC = o(n)  Sc = o(n)
def reverse(arr):
    arr[:] = arr[::-1]

arr = [1,2,3,4]
reverse(arr) 
print(arr)
#print(" ".join(map(str,arr)))   #no need this
print(*arr)                      # o/p 4 3 2 1 unpacking   


def rec(arr,left,right):
    if left >= right:
        return
    
    arr[left],arr[right] = arr[right],arr[left]

    rec(arr,left+1,right-1)

arr = [1,2,3,4,5]
rec(arr,0,len(arr)-1)
print(arr)    

def rec(arr,left,right):
    if left >= len(arr)//2:
        return
    
    arr[left],arr[right] = arr[right],arr[left]

    rec(arr,left+1,right-1)

arr = [1,2,3,4,5]
rec(arr,0,len(arr)-1)
print(arr)