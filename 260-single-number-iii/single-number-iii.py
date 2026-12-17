class Solution:
    def singleNumber(self, nums: list[int]) -> list[int]:
        l=[]
        dict1={}
        for i in nums:
           dict1[i]=dict1.get(i,0)+1
        for k,v in dict1.items():
            if v==1:
               l.append(k)
        return l
            
        