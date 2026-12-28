class Solution:
    def decrypt(self, code: list[int], k: int) -> list[int]:
        m=code.copy()
        t=code+m
        if k==0:
           for i in range(len(code)):
               code[i]=0
           return code
        elif k>0:
           i=0
        
           while i<len(code):
               code[i]=sum(t[i+1:k+1+i:1])
               i+=1
           return code   
        else:
           i=0
           while i<len(code):
               code[i]=sum(t[i+len(code)-1:i+len(code)+k-1:-1])
               i+=1
           return code
        