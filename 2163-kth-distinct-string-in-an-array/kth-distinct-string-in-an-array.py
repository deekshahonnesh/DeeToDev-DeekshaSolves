class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        dict1={}
        for i in arr:
           dict1[i]=dict1.get(i,0)+1
        c=1
        for key,v in dict1.items():
           if v==1:
              if c==k:
                 return key
              c+=1
        return ""
        