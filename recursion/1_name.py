def rec(name,count,n):
    if count == n:
        return
    print(name)
      
    rec(name,count+1,n)

rec("manasa",0,5)


class solution:
    def p_name(self,name,count,n):
        if count == n:
            return
        
        print(name)
        self.p_name(name,count+1,n)

s = solution()
s.p_name("Ram",0,5)