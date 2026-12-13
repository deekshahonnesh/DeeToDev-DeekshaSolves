class Solution:
    def replaceDigits(self, s: str) -> str:
        k=list(s)
        for i in range(1,len(k),2):
           k[i]=chr(ord(k[i-1])+int(k[i]))
        return ''.join(k)
        