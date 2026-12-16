class Solution:
    def findContentChildren(self, g: list[int], s: list[int]) -> int:
        g.sort()
        s.sort()   
        c=0
        k=0
        while c<len(g) and k<len(s):
             if g[c]<=s[k]:
                c+=1
             k+=1
        return c