class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        dict1={}
        for i in nums:
           dict1[i]=dict1.get(i,0)+1
        m=sorted(dict1.items(),key=lambda x:x[1],reverse=True)
        list1=[]
        for j in range(k):
           list1.append(m[j][0])
        return list1
        