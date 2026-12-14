class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        visited = set()
        adjList = {i:[] for i in range(numCourses)}
        for node, neighbor in prerequisites:
            adjList[node].append(neighbor)
        
        def dfs(node):
            if node in visited:
                return False
            if adjList[node] == []:
                return True
            visited.add(node)
            for neighbor in adjList[node]:
                if not dfs(neighbor):
                    return False
            visited.remove(node)
            adjList[node] = []
            return True

        for node in range(numCourses):
            if not dfs(node):
                return False
        return True