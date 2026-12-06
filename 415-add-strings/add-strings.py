class Solution:
    def addStrings(self, num1: str, num2: str) -> str:
        k=num1[::-1]
        l=num2[::-1]
        carry=0
        result=[]
        for i in range(max(len(k),len(l))):
            digit1=int(k[i]) if i<len(k) else 0
            digit2=int(l[i]) if i<len(l) else 0
            total=digit1+digit2+carry
            carry=total//10
            result.append(str(total%10))
        if carry:
            result.append(str(carry))
        return ''.join(result[::-1])
        




            
        
        


        