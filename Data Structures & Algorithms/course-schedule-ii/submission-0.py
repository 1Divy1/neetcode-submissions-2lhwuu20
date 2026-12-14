class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        res = []
        visited = set()
        adjList = {i:[] for i in range(numCourses)}
        for node, neighbor in prerequisites:
            adjList[node].append(neighbor)
        
        def dfs(node):
            if node in visited:
                return False
            if adjList[node] == []:
                if node not in res:
                    res.append(node)
                return True
            visited.add(node)
            for neighbor in adjList[node]:
                if not dfs(neighbor):
                    return False
            res.append(node)
            visited.remove(node)
            adjList[node] = []
            return True

        for node in range(numCourses):
            if not dfs(node):
                return []
        return res