class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        res = []
        cycle, visited = set(), set()
        adjList = {i:[] for i in range(numCourses)}
        for node, neighbor in prerequisites:
            adjList[node].append(neighbor)
        
        def dfs(node):
            if node in cycle:
                return False
            if node in visited:  # we finished with this node, it's no longer a concern
                return True
            cycle.add(node)
            for neighbor in adjList[node]:
                if not dfs(neighbor):
                    return False
            cycle.remove(node)
            visited.add(node)
            res.append(node)
            return True

        for node in range(numCourses):
            if not dfs(node):
                return []
        return res