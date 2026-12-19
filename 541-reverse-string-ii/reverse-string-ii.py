class Solution:
    def reverseStr(self, s: str, k: int) -> str:
        i = 0
        j = k
        while i < len(s):
            sub = s[i:j]
            s = s[:i] + sub[::-1] + s[j:]  # Updates ONLY the exact spot between i and j
            i = i + (2 * k)
            j = i + k
        return s
