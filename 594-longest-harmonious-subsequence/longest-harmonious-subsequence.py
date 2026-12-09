class Solution:
    def findLHS(self, nums: list[int]) -> int:
        dict1={}
        list1=[]
        for m in nums:
            dict1[m]=dict1.get(m,0)+1
        max_len = 0
        for num in dict1:
           if num + 1 in dict1:
               max_len = max(max_len, dict1[num] + dict1[num + 1])
            
        return max_len
