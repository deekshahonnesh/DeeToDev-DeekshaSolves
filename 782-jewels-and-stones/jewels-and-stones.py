class Solution:
    def numJewelsInStones(self, jewels: str, stones: str) -> int:
        c=0
        m=set(jewels)
        for i in m:
           k=stones.count(i)
           c+=k
        return c