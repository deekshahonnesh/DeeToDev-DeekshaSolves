class Solution:
    def findShortestSubArray(self, nums: List[int]) -> int:
         
         count = {}
         first = {}
         last = {}
    
         for index, num in enumerate(nums):
             if num not in first:
                first[num] = index
             last[num] = index
             count[num] = count.get(num, 0) + 1
        
         max_freq = max(count.values())
         min_length = len(nums)
    
         for num in count:
             if count[num] == max_freq:
                length = last[num] - first[num] + 1
                min_length = min(min_length, length)
            
         return min_length
