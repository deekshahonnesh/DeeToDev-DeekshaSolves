class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        num_set = set(nums)
        l=[]
        for i in range (1,len(nums)+1):
           if i not in num_set:
              l.append(i)
        return l
        