class Solution:
    def restoreString(self, s: str, indices: list[int]) -> str:
            paired = zip(indices, s)
        
        # 2. Sort the pairs based on the target index using a lambda
            sorted_pairs = sorted(paired, key=lambda pair: pair[0])
        
        # 3. Use map() + lambda to extract just the characters from the sorted pairs
            chars = map(lambda pair: pair[1], sorted_pairs)
        
        # 4. Use reduce() + lambda to combine all characters into one final string
            return reduce(lambda acc, char: acc + char, chars)

        