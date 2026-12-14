class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        res = []      
        visiting = set() 
        done = set() 
        adjList = {i:[] for i in range(numCourses)}
        for node, neighbor in prerequisites:
            adjList[node].append(neighbor)  

        def dfs(node):
            if node in visiting:
                return False
            if node in done:  
                return True
            visiting.add(node)
            for neighbor in adjList[node]:
                if not dfs(neighbor):
                    return False
            visiting.remove(node)
            done.add(node)
            res.append(node) 
            return True

        for node in range(numCourses):
            if not dfs(node):
                return []
        return res