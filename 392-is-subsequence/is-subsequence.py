class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        if s==t or s=="":
           return True 
        list1=[]
        for i in s:
           
              s=0 if len(list1)==0  else list1[-1]+1
              idx = t.find(i, s)
        
              if idx == -1:  # Catches both "not found" AND "start >= len(t)"
                 return False
              list1.append(idx)
        
        return True
