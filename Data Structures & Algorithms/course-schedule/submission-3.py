from collections import defaultdict

class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph = defaultdict(list)
        for (a, b) in prerequisites:
            graph[a].append(b)
        
        def cycle(v, visited):
            if visited[v]:
                return True
            
            visited[v] = True
            for u in graph[v]:
                if cycle(u, visited):
                    return True
            visited[v] = False
            return False

        visited = [False] * numCourses
        for node in range(numCourses):
            if cycle(node, visited):
                return False
        return True

        
        
        


        
    