class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges) > n - 1:
            return False
        
        visited = set()
        adjList = {i:[] for i in range(n)}
        for node, neighbor in edges:
            adjList[node].append(neighbor)
            adjList[neighbor].append(node)
        
        def dfs(node, parent):
            if node in visited:
                return False
            visited.add(node)
            for neighbor in adjList[node]:
                if neighbor == parent:
                    continue
                if not dfs(neighbor, node):
                    return False
            return True
        
        return dfs(0, -1) and len(visited) == n