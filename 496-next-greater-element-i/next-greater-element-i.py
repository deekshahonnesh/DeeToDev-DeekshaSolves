class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        l=[]
        i=0
        while i<len(nums1):
        
             m=nums2.index(nums1[i])
             for j in range(m,len(nums2)):

                 if j+1==len(nums2):
                    l.append(-1)
                    break

                 elif nums2[m]<nums2[j+1]:
                      l.append(nums2[j+1])
                      break
        
            
             i+=1
        return l