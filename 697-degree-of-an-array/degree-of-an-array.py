class Solution:
    def findShortestSubArray(self, nums: List[int]) -> int:
        count = {}
        
        for i in nums:
            count[i] = count.get(i, 0) + 1
            
        value = max(count.values())
        ans = len(nums)
        
        for k in count:
            if count[k] == value:
                m = []
                first = nums.index(k)
                last = len(nums) - 1 - nums[::-1].index(k)
                
                for i in nums[first : last + 1]:
                    m.append(i)
                    if m.count(k) == value:
                        ans = min(ans, len(m))
                        break
                        
        return ans
