class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # build a directed graph, [a, b] means a points to b
        # if we detect cycles in the graph, we can't finish the prerequisites
        preMap = {i : [] for i in range(numCourses)}
        for crs, pre in prerequisites:
            preMap[crs].append(pre)
        
        # create a global set and detect cycle for each path
        visited = set()
        def dfs(crs):
            if crs in visited:
                return False
            # does 'not preMap[crs]' work?
            if preMap[crs] == []:
                return True
            
            visited.add(crs)
            for pre in preMap[crs]:
                if not dfs(pre):
                    return False
            # clean up the set for the next path
            visited.remove(crs)
            preMap[crs] = []
            return True
            
        for i in range(numCourses):
            if not dfs(i):
                return False
        return True 
        