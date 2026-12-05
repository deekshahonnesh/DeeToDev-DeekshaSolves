class Solution:
    def kthCharacter(self, k: int) -> str:
        word = "a"  # Lives in the outer function scope
        
        def helper():
            nonlocal word  # Allows the closure to modify the outer 'word'
            if len(word) >= k:
                return word[k - 1]
            
            for ch in word:
                word += 'a' if ch == 'z' else chr(ord(ch) + 1)
                
            return helper()
            
        return helper()

        