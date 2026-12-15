from collections import defaultdict

class Solution:
    def validPath(self, n: int, edges: list[list[int]], source: int, destination: int) -> bool:
        # ---------------------------------------------------
        # BLOCK 1: Build the Graph (Adjacency List)
        # ---------------------------------------------------
        graph = defaultdict(list)
        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)  # Both ways because there are no arrows (undirected)

        # ---------------------------------------------------
        # BLOCK 2: Explore the Graph (DFS)
        # ---------------------------------------------------
        visited = set()

        def dfs(current_node):
            # 1. Did we reach our target?
            if current_node == destination:
                return True
            
            # 2. Mark current node so we don't visit it again
            visited.add(current_node)
            
            # 3. Check all connected neighbors
            for neighbor in graph[current_node]:
                if neighbor not in visited:
                    # If any neighbor leads to the destination, pass True back up!
                    if dfs(neighbor):
                        return True
                        
            # 4. Dead end: none of the neighbors reached the destination
            return False

        # Start exploring from the source node
        return dfs(source)
