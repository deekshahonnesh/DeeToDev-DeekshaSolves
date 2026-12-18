class Solution:
    def findRelativeRanks(self, score: List[int]) -> List[str]:
        l = score.copy()
        k = sorted(score)[::-1]
        i = 0
        while i < len(k):
            idx = l.index(k[i])
            if i == 0:
                l[idx] = "Gold Medal"
            elif i == 1:
                l[idx] = "Silver Medal"
            elif i == 2:
                l[idx] = "Bronze Medal"
            else:
                l[idx] = str(i + 1)
            i += 1
        return l
