class Solution:
    def secondHighest(self, s: str) -> int:
        m=set(s)
        j=[]
        for i in m:
           if i.isdigit():
              j.append(int(i))
        if len(j)>=2:
           j.sort()
           return j[-2]
        else:
           return -1
        