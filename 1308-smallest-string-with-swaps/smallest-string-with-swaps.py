class Solution:
    from collections import defaultdict

    def smallestStringWithSwaps(self,s: str, pairs: list[list[int]]) -> str:
    # 1. Build the map of bridges (both directions!)
        bridges = defaultdict(list)
        for a, b in pairs:
            bridges[a].append(b)
            bridges[b].append(a)
        
        visited = set()
        result = list(s)
    
    # 2. DFS function to walk across bridges and collect one whole island
        def explore_island(dot, island_dots):
             visited.add(dot)
             island_dots.append(dot)
             for neighbor in bridges[dot]:
                if neighbor not in visited:
                   explore_island(neighbor, island_dots)
                
    # 3. Check every index in the string
        for i in range(len(s)):
           if i not in visited:
              island_dots = []
              explore_island(i, island_dots)  # Gather all connected indices
            
            # Grab the letters on this island and sort both indices & letters
              island_dots.sort()
              island_letters = sorted(result[dot] for dot in island_dots)
            
            # Put the sorted letters back into the sorted positions
              for dot, letter in zip(island_dots, island_letters):
                  result[dot] = letter
                
        return "".join(result)
