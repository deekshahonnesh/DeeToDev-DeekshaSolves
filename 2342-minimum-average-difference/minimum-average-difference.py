class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        list2 = []
        
        sum1 = nums[0]
        len1 = 1
        
        sum2 = sum(nums) - nums[0]
        len2 = len(nums) - 1
        
        if len2 > 0:
            for i in range(1, len(nums)):
                list2.append(abs((sum1 // len1) - (sum2 // len2)))
                
                # Update running sums and lengths instead of using .append() and .remove()
                sum1 += nums[i]
                len1 += 1
                sum2 -= nums[i]
                len2 -= 1
                
            # Final index check (same as your code)
            list2.append(abs((sum1 // len1) - 0))
        else:
            return 0
            
        k = min(list2)
        return list2.index(k)
