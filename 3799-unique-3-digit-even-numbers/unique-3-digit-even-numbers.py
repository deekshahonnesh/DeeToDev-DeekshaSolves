class Solution:
    def totalNumbers(self, digits: List[int]) -> int:
        result = set()
        used = [False] * len(digits)
        cache = set()

        def backtrack(current_num, length):
            state = (current_num, length, tuple(used))
            if state in cache:
                return
            cache.add(state)

            if length == 3:
                if current_num % 2 == 0:
                    result.add(current_num)
                return

            for i in range(len(digits)):
                if used[i]:
                    continue
                if length == 0 and digits[i] == 0:
                    continue

                used[i] = True
                backtrack(current_num * 10 + digits[i], length + 1)
                used[i] = False

        backtrack(0, 0)
        return len(result)
